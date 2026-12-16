"""Shared helper: the 'Report a problem with this page' line that ends every page."""
from urllib.parse import quote

REPO = "https://github.com/mrhunsaker/BrailleBlaster_Manual"
PREFIX = "Report a problem with this page:"

def feedback_line(title, filename):
    body = (f"Page: {filename}\nTask or section:\nBrailleBlaster version (Help > About):\n"
            "What I expected:\nWhat happened:\n\nDo not include student information.")
    url = f"{REPO}/issues/new?title={quote('Problem on page: ' + title, safe='')}&body={quote(body, safe='')}"
    return f"{PREFIX} [open a GitHub issue form for this page]({url}). It opens outside this manual. Do not put student information in it."
