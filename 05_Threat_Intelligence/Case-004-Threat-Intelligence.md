# Case 004 – Threat Intelligence Investigation

## VirusTotal
- **Investigated URL**: `hxxps://wizardstriker[.]com/index.php?search=4&d48584&nptci=990-109&lm=37692VGVB1722791&sd=5&page=RP6S0amLpFHKxPP` (and `hxxp://wizardstriker[.]com/rd/index.php?search=5&d48584&klyjt=990-109&lm=37692BANI1722791&sd=5&page=HTyEpMMkGRySWKo`)
- **Detection Ratio**: `4/93`
- **Domain Reputation**: Malicious / Spyware and Malware (`wizardstriker.com`)
- **Relevant Security Vendor Findings**: 4 out of 93 security vendors flagged the URL/domain for malicious activity, spyware, and malware, while the remaining engines had not yet indexed the unique query-string parameters.

## PhishTank
- **URL**: `hxxps://wizardstriker[.]com/index.php?search=4&d48584&nptci=990-109&lm=37692VGVB1722791&sd=5&page=RP6S0amLpFHKxPP`
- **Reported Status**: Not Reported / Not Found in PhishTank (`"Nothing known about this URL"`)
- **Verification Status**: Unverified / Not Applicable (No existing community submission record for this unique tracking URL)

## MXToolbox
- **Sender Domain**: `tyuigridironpicksin02.onmicrosoft.com`
- **MX Record**: `tyuigridironpicksin02.mail.protection.outlook.com` (Preference: `0`, IPv4: `52.101.202.153`, IPv6: `2a01:111:f403:f910::1`, Microsoft Corporation AS8075, TTL: `60 min`)
- **SPF**: `v=spf1 include:spf.protection.outlook.com -all` (Strict hard-fail `-all` policy authorizing only Microsoft Exchange Online; fails when relayed through external/unauthorized infrastructure)
- **DMARC**: No DMARC record published (`No DMARC Record found` / `DMARC Policy Not Enabled`; `BIMI Record Published` warning)

## Overall Threat Intelligence Assessment
Even though PhishTank has no record for the exact URL—which happens frequently when attackers append randomized per-recipient query parameters (`nptci`, `lm`, `page`)—VirusTotal flagged `wizardstriker[.]com` at 4/93 for malicious spyware and malware. On the mail side, `tyuigridironpicksin02.onmicrosoft.com` enforces a strict SPF `-all` record allowing only `spf.protection.outlook.com` and has no DMARC policy configured, matching the authentication failures and deceptive routing seen in the email headers. Putting the malware/spyware detections together with the spoofed `.onmicrosoft.com` sender infrastructure, I'm treating Case 004 as a confirmed malicious lure, quarantining the email, and blocking `wizardstriker[.]com` and the sending domain.

## Evidence
![Google Messageheader analysis](../08_Screenshots_Evidence/Case004/case004_Virustotal.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case004/case004_PhishTank.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case004/case004_MXlookup.png)
