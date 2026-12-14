# Case 005 – Email Header Analysis

## Email Information

 **Case ID:** CASE-005
 **Email Subject:** Condições para renegociação de débitos disponíveis - ID: 218337801
 **Sender Address:** Notificacao Desenrola Brasil `<consultardebitos@desenrolabrasil640146044>`
 **Recipient:** `phishing@pot`
 **Date:** September 2, 2026, at 11:55:25 PM (GMT+5:30)
 **Message-ID:** `ff1edfdf-36df-48da-97d9-469623a7e6b7@BL02EPF0002992D.namprd02.prod.outlook.com`

## Authentication Results

 **SPF:** None
 **DKIM:** None
 **DMARC:** None

## Routing Information

 **Originating IP:** Not listed / Hidden (no external originating IP shown in the single hop)
 **Sending Mail Server:** `BL02EPF0002992D.namprd02.prod.outlook.com` (flagged as `Using Custom Mailer v1.0`)
 **Received Chain:**
  1. Hop 0: Sent from `BL02EPF0002992D.namprd02.prod.outlook.com` to `CH2PR16CA0011.outlook.office365.com` (11:55:25 PM)
 **Suspicious Routing Observations:**
   The sender domain (`desenrolabrasil640146044`) is completely invalid—it does not even have a proper top-level domain like `.com` or `.gov.br`.
   The header tool flags the sender as `Using Custom Mailer v1.0`, which is a common sign of a custom phishing script or bulk-mailing tool rather than a legitimate mail server.
   There is no external originating IP recorded in the hop chain before hitting Microsoft's receiving servers (`namprd02.prod.outlook.com`).

## Investigation Findings

1. **Malformed Sender Domain & Custom Mailer:** The sender address (`consultardebitos@desenrolabrasil640146044`) uses a fake domain with random numbers and no valid extension (`.com`, `.br`, etc.), and the header shows `Using Custom Mailer v1.0`. Legitimate government programs would never send emails from a broken domain or custom script.
2. **Zero Email Authentication:** SPF, DKIM, and DMARC all returned `none`. Because the sender domain isn't a real registered domain, there are no DNS authentication records to verify the sender's identity.
3. **Government Program Impersonation (Social Engineering):** The display name ("Notificacao Desenrola Brasil") and Portuguese subject line (*"Conditions for debt renegotiation available - ID: 218337801"*) impersonate Brazil's real *Desenrola Brasil* debt-relief program to trick victims into clicking malicious payment or credential-harvesting links.

## Analyst Conclusion

Based on the headers in the screenshot, this email is **definitely a phishing attempt**. The invalid sender domain (`desenrolabrasil640146044`), the `Custom Mailer v1.0` signature, the complete lack of SPF/DKIM/DMARC authentication, and the impersonation of a Brazilian government debt program are clear indicators of a malicious phishing campaign.

*Next Steps:* Block and purge the message immediately, add the sender pattern and subject ID format to email filtering rules, and escalate to L2 if any user interacted with it.

## Evidence

![Google Messageheader analysis](../08_Screenshots_Evidence/case005_messageheader_tool.png)