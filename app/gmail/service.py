import base64  #decode gmail base64 encoded email content
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from app.gmail.auth import get_gmail_service

from app.gmail.cleaner import clean_email_body

from email.message import EmailMessage

def decode_email_body(data: str) -> str:
    '''Decode Gmail's URL-safe Base64 email body'''

    decoded_bytes = base64.urlsafe_b64decode(
        data + '=' * (-len(data) % 4)
    )

    return decoded_bytes.decode('utf-8', errors='replace')


def extract_email_body(payload: dict) -> str:
    '''Extract plain-text body, falling back to HTML'''

    plain_text = None
    html_text = None

    def traverse(part):
        nonlocal plain_text, html_text

        mime_type = part.get('mimeType', '')
        body_data = part.get('body', {}).get('data')

        # Emails can have different MIME types:
        # - text/plain: Normal text email.
        # - text/html: HTML-formatted email.

        if mime_type == 'text/plain' and body_data and plain_text is None:
            plain_text = decode_email_body(body_data)

        elif mime_type == 'text/html' and body_data and html_text is None:
            html_text = decode_email_body(body_data)

        for child in part.get('parts', []):
            traverse(child)

    traverse(payload)

    if plain_text:
        return plain_text.strip()

    if html_text:
        from html import unescape
        from html.parser import HTMLParser

        class HTMLTextExtractor(HTMLParser):
            def __init__(self):
                super().__init__()
                self.text = []

            def handle_data(self, data):
                self.text.append(data)

        parser = HTMLTextExtractor()
        parser.feed(html_text)

        return unescape(' '.join(parser.text)).strip()

    return ""

def get_latest_emails(max_results: int = 10) -> list[dict]:
    '''fetch latest emails from Gmail inbox'''

    service = get_gmail_service()

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for message in messages:

        email_data = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        payload = email_data.get("payload", {})
        headers = payload.get("headers", [])

        header_map = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        date_value = header_map.get("date", "")

        try:
            email_date = parsedate_to_datetime(date_value)
        except (TypeError, ValueError):
            internal_date = email_data.get("internalDate")

            email_date = (
                datetime.fromtimestamp(
                    int(internal_date) / 1000,
                    tz=timezone.utc
                )
                if internal_date
                else None
            )

        email = {
            "id": email_data["id"],
            "thread_id": email_data.get("threadId"),
            "sender": header_map.get("from", ""),
            "recipient": header_map.get("to", ""),
            "subject": header_map.get("subject", "(No Subject)"),
            "date": email_date,
            "body": clean_email_body(extract_email_body(payload))
        }

        emails.append(email)

    return emails



def create_gmail_draft(
    recipient: str,
    subject: str,
    body: str,
    thread_id: str | None = None
) -> dict:
    """
    Create a Gmail draft without sending the email.
    """

    service = get_gmail_service()

    # Create an email message
    message = EmailMessage()

    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    # Encode email message using URL-safe Base64
    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode("utf-8")

    draft_body = {
        "message": {
            "raw": encoded_message
        }
    }

    # Attach draft to an existing Gmail thread if provided
    if thread_id:
        draft_body["message"]["threadId"] = thread_id

    # Create draft (does NOT send the email)
    draft = service.users().drafts().create(
        userId="me",
        body=draft_body
    ).execute()

    return {
        "draft_id": draft["id"],
        "message_id": draft["message"]["id"],
        "status": "created"
    }
