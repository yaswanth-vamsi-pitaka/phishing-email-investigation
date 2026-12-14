# Case 001 – Threat Intelligence Investigation

## VirusTotal
- **Investigated URL**: hxxp://cricktoon[.]org/4dsrsD22853Tgos1483gacogkhmvo124ZAGJWXKXTKCWYEC105755EDKY645154p1
- **Detection Ratio**: 13/93
- **Domain Reputation**: 13/93  
- **Relevant Security Vendor Findings**: 13 out of 93 security engines flagged this URL/domain as malicious or suspicious (such as phishing, fraud, or unwanted/malicious redirect activity), while the remaining 80 engines had no detection—a very common pattern for freshly generated or campaign-specific tracking links before every vendor updates its signatures.


## PhishTank
- **URL**: cricktoon[.]org/4dsrsD22853Tgos1483gacogkhmvo124ZAGJWXKXTKCWYEC105755EDKY645154p1
- **Reported Status**: Not Reported / Not Found in PhishTank ("Nothing known about this URL")
- **Verification Status**: Unverified / Not Applicable (No existing submission record to verify)


## MXToolbox
- **Sender Domain**: zenithgrouptng557.onmicrosoft.com
- **MX Record**: zenithgrouptng557.mail.protection.outlook.com (Preference: 0, IPv4: 52.101.202.165 / IPv6: 2a01:111:f403:f804::7, Microsoft Corporation AS8075)
- **SPF**: Failed 
- **DMARC**: No DMARC record published (No DMARC Record found / DMARC Policy Not Enabled)


## Overall Threat Intelligence Assessment
Looking at everything together for Case 001, the link (hxxp://cricktoon[.]org/4dsrsD22853Tgos1483gacogkhmvo124ZAGJWXKXTKCWYEC105755EDKY645154p1) got 13/93 detections on VirusTotal with a "Phishing and other frauds" reputation, while PhishTank showed nothing for that exact URL—which makes total sense since attackers generate random tracking strings per email and a missing PhishTank entry doesn't make a link safe. The MX lookup on zenithgrouptng557.onmicrosoft.com pointed to Microsoft Exchange Online (zenithgrouptng557.mail.protection.outlook.com) with no DMARC record in place, and the message itself failed SPF and DKIM while coming from a different relay and pushing a no-deposit 5X multiplier lure on cricktoon.org (a domain we also saw in Case 003). Put all of that together, and I'd treat this as a malicious phishing lure—I'm flagging it as malicious, blocking cricktoon.org and the sender/domain, and keeping users well away from the links.

## Evidence
![Google Messageheader analysis](../08_Screenshots_Evidence/Case001/case001_Virustotal.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case001/case001_PhishTank.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case001/case001_MXlookup.png)
