from app.gmail.auth import get_gmail_service
from app.gmail.cleaner import clean_email_body

from app.gmail.cleaner import clean_email_body

sample = """
Easily apply
<ul style="list-style-type:circle">
    <li>Flutter Developer</li>
    <li>Android and iOS development</li>
</ul>
"""

print(clean_email_body(sample))