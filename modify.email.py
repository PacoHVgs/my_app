from pathlib import Path
from email import policy
from email.parser import BytesParser
from email.generator import BytesGenerator
from email.headerregistry import Address
from email.utils import format_datetime
from datetime import datetime, timezone
import io, re, html

src = Path("RE_ Almex _ Derevo_ Documentación C-Agent Wiki.eml")
out = Path("RE_ Almex _ Derevo_ Documentación C-Agent Wiki Imagenes.eml")

with src.open("rb") as f:
    msg = BytesParser(policy=policy.default).parse(f)

# Requested top-level metadata.
msg.replace_header("Subject", "RE: Almex | Derevo: Documentación C-Agent Wiki Imagenes")
# Use the same UTC time-of-day as the original while changing the calendar date.
new_dt = datetime(2026, 7, 5, 21, 2, 35, tzinfo=timezone.utc)
msg.replace_header("Date", format_datetime(new_dt))

new_text = (
    "Hola Francisco.\r\n\r\n"
    "Como lo comentamos durante la reunión, el documento de Discovery cubre el requerimiento del Agente de wiki que estará alimentándose de "
    "la WIKI texto complementado por imagenes, por lo que doy mi VoBo."
)

# Replace only the leading reply text, preserving the quoted thread and MIME structure.
for part in msg.walk():
    ctype = part.get_content_type()
    if ctype == "text/plain":
        text = part.get_content()
        marker_candidates = ["\r\nSaludos", "\nSaludos", "\r\nFrom:", "\nFrom:"]
        positions = [text.find(m) for m in marker_candidates if text.find(m) != -1]
        cut = min(positions) if positions else len(text)
        tail = text[cut:]
        part.set_content(new_text + tail, subtype="plain", charset="utf-8")
    elif ctype == "text/html":
        text = part.get_content()
        # Preserve the rest of the HTML after the first reply block, if detectable.
        markers = [
            re.search(r'(?i)<[^>]*>\s*Saludos', text),
            re.search(r'(?i)<div[^>]*id=["\']divRplyFwdMsg["\']', text),
            re.search(r'(?i)<hr[^>]*>', text),
        ]
        valid = [m.start() for m in markers if m]
        cut = min(valid) if valid else len(text)
        tail = text[cut:]
        replacement = (
            "<p>Hola Francisco.</p>"
            "<p>Como lo comentamos durante la reunión, el documento de Discovery cubre el requerimiento del Agente de wiki que estará alimentándose de "
            "la WIKI texto complementado por imagenes, por lo que doy mi VoBo</p>"
        )
        part.set_content(replacement + tail, subtype="html", charset="utf-8")

with out.open("wb") as f:
    BytesGenerator(f, policy=policy.default).flatten(msg)

print(f"Archivo creado: {out}")