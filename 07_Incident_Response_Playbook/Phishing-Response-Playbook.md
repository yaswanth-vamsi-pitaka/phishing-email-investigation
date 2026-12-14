# Phishing Email Incident Response Playbook

## 1. Purpose
This playbook gives a clear, repeatable way to look into suspected phishing emails, spot real threats from noise, and decide what needs to happen next. I put this together as a personal reference guide so every investigation follows the same practical steps without missing small details.

## 2. Initial Detection
- Pick up the user-reported email or email security alert and note the arrival time and reporter details.
- Assign or record the incident ID (`CASE-XXX` or ticket number).
- Grab the original message (ideally as an `.eml` file with full headers intact) and save a copy in a safe analysis folder before opening or clicking anything.

## 3. Investigation
- **Sender & Recipient Details:** Check the `From`, `Return-Path`, `Reply-To`, and `To` addresses—look for display-name tricks, mismatched reply addresses, or random/throwaway domains (like `.onmicrosoft.com` or malformed domains missing a top-level domain).
- **Email Headers:** Trace the `Received` hops from bottom to top to see where the email actually started and which relays or sending IPs handled it.
- **Authentication (SPF, DKIM, DMARC):** Check whether SPF, DKIM, and DMARC passed or failed, and look up the live DNS/MX/SPF/DMARC records when a header looks suspicious or has no DMARC policy.
- **Email Content:** Read the message for urgency, financial/account/government lures, grammar or formatting slips, and hidden HTML tricks. If the HTML is encoded (such as Base64 or quoted-printable) or split across lines with `=`, decode/join it before searching for links.
- **Extract IOCs:** Pull out domains, URLs, IP addresses, sender addresses, and attachment names or hashes. Defang URLs and domains (`hxxp`, `[.]`) when writing notes so nobody clicks them by accident.
- **URLs & Attachments:** Look closely at where links actually point—watch out for `@` host-confusion tricks (where the real destination sits after `@`), tracking parameters, and redirects. Avoid opening risky attachments directly; inspect metadata or use a safe sandbox/analysis setup.
- **Threat Intelligence:** Look up domains, IPs, and URLs on tools like VirusTotal and PhishTank. Keep in mind that unique tracking links or per-recipient parameters often show up as unknown on PhishTank even when the underlying domain or infrastructure is flagged elsewhere.

## 4. Threat Assessment
- **Classification:** Label the email as **Benign**, **Suspicious**, or **Malicious** based on the combined evidence—not just a single check.
- **Potential Impact:** Figure out what the attacker wants: credential theft, payment/CPF/personal data harvesting, malware/spyware, or advance-fee replies.
- **Scope:** Check whether the same sender, domain, IP, subject, or link hit other mailboxes or showed up in earlier cases.

## 5. Containment Recommendations
- Quarantine or purge confirmed malicious emails so they don't stay in inboxes.
- Block confirmed malicious URLs, domains, sender addresses, and sending/hosting IPs across email and web controls.
- If a user may have fallen for the lure, push for a password reset and active session revocation right away.
- Flag any signs of account compromise so response steps start without delay.

## 6. Recovery
- Double-check that any affected user accounts are locked down and clean.
- Look back over sign-in and mailbox activity for unusual locations, new forwarding rules, or strange logins.
- Watch mail and web logs for follow-up waves using similar lures or infrastructure.
- Write up what was changed or blocked so the timeline is clear.

## 7. Escalation
Hand the case off to L2/L3 when:
- A user may have entered passwords, MFA codes, or sensitive personal/financial details.
- A suspicious attachment may have run or dropped something on a machine.
- Multiple people received or interacted with the same campaign.
- Account activity looks off (weird sign-ins, forwarding changes, or outbound spam).
- You need deeper access to mail gateways, EDR/endpoint logs, identity logs, or firewall/proxy telemetry that isn't available at your level.

## 8. Documentation
Keep a clean record for every case so you can look back later or hand it off smoothly:
- Incident ID and date/time
- Safe email sample (`.eml` / decoded notes)
- Extracted IOCs (defanged URLs, domains, IPs, senders, file details)
- Investigation evidence (key header lines, authentication results, content observations)
- Threat intelligence lookup results (what was checked, what came back, and any missing/unknown entries)
- Final classification and severity reasoning
- Recommended actions and containment status
- Escalation details (who it went to, why, and any investigation gaps or missing data)
