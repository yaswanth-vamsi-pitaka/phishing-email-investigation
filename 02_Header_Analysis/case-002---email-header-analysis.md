# Case 002 – Email Header Analysis

## Email Information

 **Case ID:** CASE-002
 **Email Subject:** OUR REF: AAA/P01/7367/01/10 YOUR REF: AAFR/26 FECHA: 20/ 10 / 202026
 **Sender Address:** Vingut Fernando ESQ. `<mkingston@weblinesys.com>`
 **Recipient:** `phishing@pot`
 **Date:** June 30, 2026, at 3:47:05 PM (GMT+5:30)
 **Message-ID:** `05a79720-2958-47dd-ba96-3dbca7eced61@SJ5PEPF000001D5.namprd05.prod.outlook.com`

## Authentication Results

 **SPF:** Pass (IP Unknown)
 **DKIM:** None
 **DMARC:** Pass

## Routing Information

 **Originating IP:** Unknown (not shown in the first hop)
 **Sending Mail Server:** `mail.shopsockets.com`
 **Received Chain:**
  1. Started from an `unknown` source and went to `mail.shopsockets.com` (3:47:04 PM)
  2. Sent from `SJ5PEPF000001D5.namprd05.prod.outlook.com` to the Microsoft 365 server `SJ0PR13CA0088.outlook.office365.com` (4:31:29 PM, after a 44-minute delay)
 **Suspicious Routing Observations:**
   The email started from an `unknown` IP and went through `mail.shopsockets.com`, which does not match the sender's domain (`weblinesys.com`).
   There was a 44-minute delay before it reached Microsoft's servers, which often happens when an email gets stuck in spam filters or is sent from a compromised server.

## Investigation Findings

1. **Name and Email Mismatch:** The display name says "Vingut Fernando ESQ." (making it look like a lawyer), but the actual email address is `mkingston@weblinesys.com`. This usually means the `mkingston` account was hacked or is being misused.
2. **Suspicious Subject Line:** The subject uses fake legal reference numbers (`OUR REF` / `YOUR REF`), which is a common trick in scam emails. It also has a clear typo in the year (`202026`), showing it wasn't written by a real legal office.
3. **Weak Authentication:** Even though SPF and DMARC passed, DKIM is missing (`none`) and the starting IP is hidden (`unknown`). Passing SPF just means the sending server (`shopsockets.com`) was allowed to send for that domain, which still happens if a server or account gets compromised.

## Analyst Conclusion

Based on the headers, this email is **very suspicious and looks like a scam or phishing attempt**. Even though SPF and DMARC passed, the mismatch between the sender's name and email address, the 44-minute delivery delay, the unrelated sending server (`mail.shopsockets.com`), and the obvious year typo (`202026`) in the subject line are clear warning signs.

*Next Steps:* Quarantine the email, check if other users got messages from `weblinesys.com`, and escalate to L2 if needed.


## Evidence

![Google Messageheader analysis](../08_Screenshots_Evidence/Case002/case-002_messageheader_tool.png)