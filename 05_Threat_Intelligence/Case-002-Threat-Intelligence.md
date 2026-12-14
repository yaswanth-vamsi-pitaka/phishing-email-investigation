# Case 002 – Threat Intelligence Investigation

## VirusTotal
- **Investigated URL**: None (No URLs present in Case 002 email body; investigated header/origin IPs `173.247.244.188` and `162.251.120.43` instead)
- **Detection Ratio**:  1/92 (noted 1 malicious, 1 suspicious, and 1 spam flag on both IPs)
- **Domain Reputation**: Clean(`weblinesys.com`)
- **Relevant Security Vendor Findings**: Both `173.247.244.188` and `162.251.120.43` received 1 malicious, 1 suspicious, and 1 spam flag on VirusTotal ``.


## PhishTank
- **URL**: None (No URLs in Case 002)
- **Reported Status**: N/A – No URLs present to submit or query on URL-focused PhishTank
- **Verification Status**: Unverified / Not Applicable


## MXToolbox
- **Sender Domain**: `weblinesys.com`
- **MX Record**: `[Insert live MX record from MXToolbox lookup for weblinesys.com; mail relay hostname in header is mail.shopsockets.com]`
- **SPF**: `spf=pass` in Case 002 header for `weblinesys.com` (`173.247.244.188`); `[paste exact v=spf1 record from MXToolbox SPF lookup]`
- **DMARC**: `dmarc=pass (action=none)` in Case 002 header for `weblinesys.com` (`dkim=none`); `[paste exact _dmarc TXT record/policy from MXToolbox DMARC lookup]`

## Overall Threat Intelligence Assessment:
Even though Case 002 has no URLs or attachments and `weblinesys.com` passed SPF and DMARC (`action=none`) in the headers, both infrastructure IPs (`173.247.244.188` and `162.251.120.43`) show malicious, suspicious, and spam flags on VirusTotal, the message is unsigned (`dkim=none`), and the lure uses an unsolicited "barrister" business-proposal/advance-fee pitch with a mismatched `Reply-To` (`JacksonHalls@planetmail.com`), strange date typo (`20/ 10 / 202026`), and empty `Dear ,` greeting. Treating this as a malicious advance-fee scam lure and blocking/quarantining the message and suspicious IPs/sender makes sense so no one replies and engages further.

## Evidence
![Google Messageheader analysis](../08_Screenshots_Evidence/Case002/case002_Virustotal.png)
![Google Messageheader analysis](../08_Screenshots_Evidence/Case002/case002_MXLookup.png)

