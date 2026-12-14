# CASE-002 – Final Investigation Report

## Incident Summary
A plain-text advance-fee scam email came in from `Vingut Fernando ESQ. <mkingston@weblinesys.com>` asking for a private reply to `JacksonHalls@planetmail.com` regarding a supposedly lucrative business opportunity.

## Investigation Performed
- Reviewed the routing chain and sender/reply-to headers (`weblinesys.com`, `planetmail.com`, `mail.shopsockets.com`, `173.247.244.188`, and `162.251.120.43`).
- Checked authentication results (`spf=pass`, `dkim=none`, `dmarc=pass` with `action=none`) and noted the need to verify live MX/SPF/DMARC records on `weblinesys.com`.
- Read the plain-text body for scam wording, formatting mistakes, and contact instructions.
- Confirmed there were no URLs in the message body and pivoted to header domains and IP addresses.
- Searched both IP addresses on VirusTotal and noted why PhishTank does not apply to linkless emails.

## Key Findings
1. **Header Analysis:** The message routed through `162.251.120.43` and `mail.shopsockets.com` to `173.247.244.188` with `dkim=none`, a mismatched `Reply-To` (`JacksonHalls@planetmail.com`), and `dmarc=pass (action=none)`.
2. **Content Analysis:** Classic advance-fee ("barrister") business proposal with no prior contact, an empty `Dear ,` greeting, a strange date typo (`20/ 10 / 202026`), and a push to reply off-channel.
3. **IOC Extraction:** No URLs were present; key indicators were `mkingston@weblinesys.com`, `JacksonHalls@planetmail.com`, `mail.shopsockets.com`, `173.247.244.188`, and `162.251.120.43`.
4. **Threat Intelligence:** Both `173.247.244.188` and `162.251.120.43` showed 1 malicious, 1 suspicious, and 1 spam flag on VirusTotal (exact denominator not recorded), while PhishTank was not applicable because there were no URLs to check.

## Final Classification
Malicious

## Severity
Medium – No malicious links or attachments were found in the body, so immediate malware or link-click risk is lower, but the advance-fee lure, IP flags, and missing DKIM signature make financial fraud a real concern if someone replies.

## Recommended Actions
- Block or quarantine the message, sender address `mkingston@weblinesys.com`, `Reply-To` address `JacksonHalls@planetmail.com`, and suspicious relay IPs if appropriate.
- Check if other users received the same "Barrister Vingut Fernando" message.
- Watch for any outbound replies sent to `JacksonHalls@planetmail.com`.
- If a user replied or shared sensitive or financial details, follow up with the user and initiate incident response steps.
- Escalate to L2 if any user engaged with the sender or if broader campaign activity appears.

## Analyst Conclusion
Even without a clickable URL or attachment, this email has the clear hallmarks of an advance-fee scam—unsolicited financial bait, sloppy text like `Dear ,` and `20/ 10 / 202026`, a mismatched reply address, no DKIM signing, and malicious/suspicious/spam flags on both IPs in VirusTotal. Quarantining it and preventing replies stops the scam before a user gets pulled into a conversation.

## Investigation Limitations
- Exact total vendor counts on VirusTotal for the two IPs and live MXToolbox DNS/SPF/DMARC outputs for `weblinesys.com` were not included in the notes.
