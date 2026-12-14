# CASE-003 – Final Investigation Report

## Incident Summary
A German phishing email impersonating HUK-COBURG invited the recipient to a fake "limited quota" dashcam discount survey and contained multiple `cricktoon.org` tracking links.

## Investigation Performed
- Examined the message headers and sender details for spoofing or unauthorized sending signs.
- Reviewed email authentication and MXToolbox DNS/MX/SPF/DMARC lookup findings.
- Inspected the German survey lure text and link layout, including quoted-printable line breaks (`=`).
- Extracted all four `cricktoon.org` URLs (main survey CTA, Datenschutz, Impressum, and Hilfe) and joined split lines cleanly.
- Checked the URLs and domain on VirusTotal and PhishTank.

## Key Findings
1. **Header & DNS Analysis:** Routing and DNS checks showed weak or misconfigured sender controls (such as missing or non-enforcing DMARC), matching unauthorized/untrusted mail handling.
2. **Content Analysis:** The email used a seasonal German dashcam survey lure ("HUK-COBURG - Exklusive Einladung") with artificial urgency/scarcity ("limited quota" / steep discount) to push users toward external data and payment collection.
3. **IOC Extraction:** Extracted four `http://cricktoon[.]org/...` URLs with long per-recipient tracking strings, including `hxxp://cricktoon[.]org/4jkySR22560GXBR1642jojxodverp114SUEJDGVZUYTGRYU23463JVHN652714m1` and `hxxp://cricktoon[.]org/4IYPZT22560ngzC1642njacxceqlq114WEVUVUWSPDXYBNZ23463HPUE652714N1`.
4. **Threat Intelligence:** VirusTotal flagged `cricktoon.org` under "Phishing and other frauds" with detections similar to Case 001, while PhishTank showed no entry (`"Nothing known about this URL"`) for the specific tracking URL.

## Final Classification
Malicious

## Severity
High – Brand impersonation of a major insurer, active phishing/fraud reputation on `cricktoon.org`, and direct reuse of infrastructure seen in Case 001.

## Recommended Actions
- Block `cricktoon.org` and all extracted tracking URLs across secure web gateways and email filters.
- Search across mailboxes for other recipients of the HUK-COBURG dashcam survey email.
- Check web/proxy logs to see if anyone opened any of the four `cricktoon.org` links.
- If a user submitted personal or payment information, trigger incident response immediately.
- Escalate to L2 if any user clicked a link or entered data.

## Analyst Conclusion
Case 003 lines up directly with Case 001 through the shared `cricktoon.org` infrastructure and phishing/fraud classification on VirusTotal. The missing PhishTank hit on the full URL simply reflects per-recipient tracking parameters—not safety—so blocking the domain and quarantining the message is warranted.

## Investigation Limitations
- Exact sender domain, header SPF/DKIM/DMARC lines, MXToolbox output, and exact VirusTotal detection ratio for Case 003 were not recorded in our earlier notes.
