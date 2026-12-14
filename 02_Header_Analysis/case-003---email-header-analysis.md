# Case 003 – Email Header Analysis

## Email Information

 **Case ID:** CASE-003
 **Email Subject:** phishing@pot-f-p, Ihre 60% Dashcam-Prämie läuft bald ab
 **Sender Address:** HUK-COBURG Kundenservice `<indigo.scott@update01.onmicrosoft.com>`
 **Recipient:** `phishing@pot`
 **Date:** June 30, 2026, at 10:38:08 AM (GMT+5:30)
 **Message-ID:** `CA+mwPvc_K3gjxi62W6HWGsng=ZLQmMpmMY8JbQr=DMaAGEOi-w@mail.gmail.com`

## Authentication Results

 **SPF:** Fail (IP Unknown)
 **DKIM:** Fail (Domain Unknown)
 **DMARC:** None

## Routing Information

 **Originating IP:** `2002:a0c:ee8c:0:b0:8ee:b05c:596f`
 **Sending Mail Server:** `mail-qv1-f50.google.com` / `kmta-mta-blue-0fee2b132fac4fb2d.servers.clovesoftware.com`
 **Received Chain:**
  1. Hop 0: Sent to IPv6 `2002:a0c:ee8c:0:b0:8ee:b05c:596f` (10:38:08 AM)
  2. Hop 1: Sent to `kmta-mta-blue-0fee2b132fac4fb2d.servers.clovesoftware.com` (10:38:08 AM, noted as `Originated at Gmail`)
  3. Hop 2: Sent via `[Google]` `mail-qv1-f50.google.com` over `SMTP` (10:38:10 AM, 2-second delay)
  4. Hop 3: Sent from `MWH0EPF000A6733.namprd04.prod.outlook.com` to `SJ0PR03CA0388.outlook.office365.com` (10:38:10 AM)
 **Suspicious Routing Observations:**
   The sender address uses `update01.onmicrosoft.com`, but the message is marked as `Originated at Gmail` and routes through Google (`mail-qv1-f50.google.com`) and a third-party host (`clovesoftware.com`).
   The first two hops in the table show no `From` value before hitting the IPv6 address and `clovesoftware.com`, which is typical of forwarded or relayed spoofed mail.

## Investigation Findings

1. **Authentication Failed Completely:** Both SPF and DKIM failed (`fail with IP Unknown` and `fail with domain Unknown`), and DMARC is set to `none`. The receiving side could not verify that this sender was allowed to send for `update01.onmicrosoft.com`.
2. **Brand Impersonation & Address Mismatch:** The display name says "HUK-COBURG Kundenservice" (a German insurer), while the actual email address is `indigo.scott@update01.onmicrosoft.com` and the routing points to Gmail and `clovesoftware.com`.
3. **Urgency Lure & Broken Personalization:** The German subject line translates to *"your 60% dashcam bonus is expiring soon,"* creating urgency, and includes `phishing@pot-f-p` right at the start—likely from a broken mail-merge or phishing template.

## Analyst Conclusion

Based on the headers in the screenshot, this email is **definitely a phishing attempt**. SPF and DKIM both failed, there is no DMARC enforcement, the sender domain does not match the Gmail/Clovesoftware routing path, and the subject line has a broken template tag alongside a German urgency lure.

*Next Steps:* Quarantine or block the message, check if other users received emails from `update01.onmicrosoft.com` or `clovesoftware.com`, and escalate to L2 if needed.

## Evidence

![Google Messageheader analysis](../08_Screenshots_Evidence/Case003/case003_messageheader_tool.png)
