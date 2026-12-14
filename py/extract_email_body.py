import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from email import policy
from email.parser import BytesParser
from pathlib import Path

# If running the script from the project root folder:
eml_path = Path("01_Email_Samples") / "sample-1004.eml"

# If your script is inside a subfolder (e.g., 03_Email_Content_Analysis/)
# and the samples are in 01_Email_Samples/ at the project root:
# eml_path = Path(__file__).resolve().parent.parent / "01_Email_Samples" / "case_001.eml"

with eml_path.open("rb") as file:
    msg = BytesParser(policy=policy.default).parse(file)

print("Subject:", msg["subject"])
print("From:", msg["from"])

found_plain = False
for part in msg.walk():
    content_type = part.get_content_type()
    if content_type == "text/plain":
        print("--- text/plain ---")
        print(part.get_content())
        found_plain = True
    elif content_type == "text/html" and not found_plain:
        print("--- text/html (fallback) ---")
        print(part.get_content())
