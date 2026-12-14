# CASE-004 – Final Investigation Report

## Incident Summary
A phishing email using a randomized `onmicrosoft.com` sender domain (`tyuigridironpicksin02.onmicrosoft.com`) contained `wizardstriker.com` links disguised inside an encoded HTML body.

## Investigation Performed
- Checked the sender domain `tyuigridironpicksin02.onmicrosoft.com` and ran MXToolbox MX, SPF, and DMARC lookups.
- Reviewed authentication alignment and why the email did not match legitimate sending rules.
- Checked the encoded HTML body and extracted the `wizardstriker.com` CTA, redirect, and tracking URLs.
- Searched the extracted `wizardstriker.com` URLs on VirusTotal and PhishTank.

## Key Findings
1. **Header & DNS Analysis:** MXToolbox showed MX pointing to `tyuigridironpicksin02.mail.protection.outlook.com` (`52.101.202.153` and `2a01:111:f403:f910::1`), a strict SPF record (`v=spf1 include:spf.protection.outlook.com -all`), and no DMARC record (`No DMARC Record found`).
2. **Content Analysis:** The links were embedded inside an encoded HTML body (where plain text search missed full URLs until decoded) and used query parameters (`search`, `d48584`, `lm`, `page`) to track clicks and redirect users.
3. **IOC Extraction:** Extracted `hxxps://wizardstriker[.]com/index.php?search=4&d48584&nptci=990-109&lm=37692VGVB1722791&sd=5&page=RP6S0amLpFHKxPP`, `hxxp://wizardstriker[.]com/rd/index.php?search=5&d48584&klyjt=990-109&lm=37692BANI1722791&sd=5&page=HTyEpMMkGRySWKo`, and the tracking link on `wizardstriker.com`.
4. **Threat Intelligence:** VirusTotal returned a `4/93` detection ratio flagging malicious, spyware, and malware activity, while PhishTank returned no record (`"Nothing known about this URL"`) for the parameterized URL.

## Final Classification
Malicious

## Severity
High – VirusTotal flagged the links for spyware and malware (`4/93`), the sender uses a throwaway `.onmicrosoft.com` domain with no DMARC record, and the URLs rely on tracking/redirect parameters.

## Recommended Actions
- Block `wizardstriker.com`, the extracted URLs, and `tyuigridironpicksin02.onmicrosoft.com` across email and web controls.
- Search mail logs for other recipients who received messages from `tyuigridironpicksin02.onmicrosoft.com` or containing `wizardstriker.com`.
- Check web/endpoint logs for any visits or downloads tied to `wizardstriker.com`.
- If a user visited the page or downloaded/entered anything, start incident response and check the endpoint.
- Escalate to L2 if any user clicked through or if spyware/malware exposure is suspected.

## Analyst Conclusion
With VirusTotal flagging the URLs at `4/93` for spyware and malware and `tyuigridironpicksin02.onmicrosoft.com` lacking DMARC while using a strict SPF `-all` policy, this message is clearly malicious. The lack of a PhishTank match is expected with unique query strings, so blocking the indicators and checking for user clicks is the priority.

## Investigation Limitations
- Full raw message headers and exact attachment/endpoint telemetry were not part of the recorded notes.
