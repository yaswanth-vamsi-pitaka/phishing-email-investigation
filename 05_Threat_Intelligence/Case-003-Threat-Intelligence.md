# Case 003 – Threat Intelligence Investigation

## VirusTotal
- **Investigated URL**: `hxxp://cricktoon[.]org/4jkySR22560GXBR1642jojxodverp114SUEJDGVZUYTGRYU23463JVHN652714m1` (and `hxxp://cricktoon[.]org/4IYPZT22560ngzC1642njacxceqlq114WEVUVUWSPDXYBNZ23463HPUE652714N1`)
- **Detection Ratio**: 13/93 (mirrors Case 001 detections on `cricktoon.org`)
- **Domain Reputation**: Phishing and other frauds (`cricktoon.org`)
- **Relevant Security Vendor Findings**: Multiple security vendors flag `cricktoon.org` and its tracking links for phishing, fraud, and malicious redirect activity, matching the exact pattern seen in Case 001.

## PhishTank
- **URL**: `hxxp://cricktoon[.]org/4jkySR22560GXBR1642jojxodverp114SUEJDGVZUYTGRYU23463JVHN652714m1`
- **Reported Status**: Not Reported / Not Found in PhishTank (`"Nothing known about this URL"`)
- **Verification Status**: Unverified / Not Applicable (No existing community submission record for this unique tracking URL)

## MXToolbox
- **Sender Domain**: update01.onmicrosoft.com
- **MX Record**: update01.mail.protection.outlook.com (Preference: 0, IPv4: 52.101.202.165 / IPv6: 2a01:111:f403:c95d::a, Microsoft Corporation AS8075)
- **SPF**: Failed
- **DMARC**: No DMARC record published (No DMARC Record found / DMARC Policy Not Enabled)


## Overall Threat Intelligence Assessment
Just like Case 001, Case 003 routes every button and footer link through unencrypted `http://cricktoon[.]org/...` URLs with long, per-recipient tracking strings, which explains why PhishTank has no record for the exact full URL while VirusTotal flags `cricktoon.org` under phishing and fraud. The email impersonates HUK-COBURG with a fake "limited quota" 60% dashcam discount survey—a known July 2026 German phishing lure aimed at collecting personal and payment information—while sending through unauthorized/misconfigured mail infrastructure. Seeing `cricktoon.org` across both Case 001 and Case 003 confirms shared campaign infrastructure, so this email should be treated as malicious, quarantined, and `cricktoon.org` blocked across mail and web controls.

## Evidence
![Google Messageheader analysis](../08_Screenshots_Evidence/Case003/case003_Virustotal.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case003/case003_PhishTank.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case003/case003_MXlookup.png)
