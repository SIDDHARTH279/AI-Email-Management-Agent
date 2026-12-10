import re
import unicodedata
from bs4 import BeautifulSoup, Comment
from html import unescape

# pip install beautifulsoup4 lxml
INVISIBLE_CHARS = re.compile(r"[\u00ad\u034f\u180e\u200b\u200c\u200d\u2060\ufeff]")
URL_RE = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)
HIDDEN_STYLE_RE = re.compile(
    r"display\s*:\s*none|visibility\s*:\s*hidden|max-height\s*:\s*0|font-size\s*:\s*0",
    re.IGNORECASE,
)
NON_VISIBLE_TAGS = ["script", "style", "head", "meta", "title", "svg",
                    "noscript", "template", "iframe", "object"]
BLOCK_TAGS = ["p", "div", "tr", "table", "ul", "ol", "blockquote", "section",
              "article", "header", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "hr"]


def clean_email_body(html: str) -> str:
    if not html:
        return ""

    # Decode escaped HTML fragments before parsing
    html = unescape(html)

    soup = BeautifulSoup(html, "html.parser")

    # Remove comments structurally
    for comment in soup.find_all(string=lambda s: isinstance(s, Comment)):
        comment.extract()

    # Remove non-visible elements, including hidden preheader text
    soup.find_all(NON_VISIBLE_TAGS)  # ensures tags exist before decomposing below
    for tag in soup.find_all(NON_VISIBLE_TAGS):
        tag.decompose()
    for tag in soup.find_all(hidden=True):
        tag.decompose()
    for tag in soup.find_all(attrs={"aria-hidden": "true"}):
        tag.decompose()
    for tag in soup.find_all(style=HIDDEN_STYLE_RE):
        tag.decompose()

    # Preserve structure
    for tag in soup.find_all("br"):
        tag.replace_with("\n")
    for tag in soup.find_all(BLOCK_TAGS):
        tag.insert_before("\n")
        tag.insert_after("\n")
    for tag in soup.find_all(["td", "th"]):
        tag.insert_after(" ")
    for tag in soup.find_all("li"):
        tag.insert_before("\n- ")
        tag.insert_after("\n")

    text = soup.get_text()  # BeautifulSoup already decodes HTML entities

    # Clean characters
    text = INVISIBLE_CHARS.sub("", text)
    text = unicodedata.normalize("NFKC", text).replace("\xa0", " ")

    # Normalize whitespace
    lines = [re.sub(r"[ \t\r\f\v]+", " ", line).strip() for line in text.splitlines()]
    text = "\n".join(line for line in lines if line)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()