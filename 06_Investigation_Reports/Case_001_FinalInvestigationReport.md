# CASE-001 – Final Investigation Report

## Incident Summary
A suspicious email arrived using an external/unauthorized relay and pointed to a `cricktoon.org` link tied to a promotional/multiplier lure (also seen in the `cricktoon.org` campaign cluster).

## Investigation Performed
- Examined the sender address (`zenithgrouptng557.onmicrosoft.com`) and mail routing headers.
- Reviewed SPF, DKIM, and DMARC authentication results along with MXToolbox DNS records.
- Reviewed the email body and lure language.
- Extracted the `cricktoon.org` URL and sender/infrastructure indicators.
- Checked indicators on VirusTotal and PhishTank.

## Key Findings
1. **Header & DNS Analysis:** The sender domain `zenithgrouptng557.onmicrosoft.com` uses Microsoft Exchange Online (`zenithgrouptng557.mail.protection.outlook.com`) with no DMARC record in place, and the message failed SPF and DKIM while routing through an unauthorized relay.
2. **Content Analysis:** The email pushed a high-urgency lure (such as a no-deposit 5X multiplier offer) designed to get the recipient to click through to an external site.
3. **IOC Extraction:** Extracted the tracking link `hxxp://cricktoon[.]org/4dsrsD22853Tgos1483gacogkhmvo124ZAGJWXKXTKCWYEC105755EDKY645154p1` and sender domain `zenithgrouptng557.onmicrosoft.com`.
4. **Threat Intelligence:** VirusTotal flagged the link with 13/93 detections under "Phishing and other frauds," while PhishTank had no entry for that exact randomized tracking link.

## Final Classification
Malicious

## Severity
High – Confirmed malicious reputation on VirusTotal, failed email authentication on a randomized `.onmicrosoft.com` domain, and shared infrastructure with another malicious case (`cricktoon.org`).

## Recommended Actions
- Block `cricktoon.org`, the full tracking URL, and `zenithgrouptng557.onmicrosoft.com` across email and web security controls.
- Search mail logs for other recipients who received emails from `zenithgrouptng557.onmicrosoft.com` or containing `cricktoon.org`.
- Check proxy and click logs to see if any users visited the link.
- If any user entered credentials or personal details, start the account compromise response right away.
- Escalate to L2 if any user clicked the link or interacted with the lure.

## Analyst Conclusion
Everything points to a real phishing/
