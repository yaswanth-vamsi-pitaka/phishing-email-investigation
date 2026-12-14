# Phishing Email Investigation and Analysis

## Project Overview
This repository is my personal project walking through how an entry-level SOC analyst investigates suspected phishing emails from start to finish. Across five email samples (`CASE-001` through `CASE-005`), I practiced reading mail headers, decoding encoded bodies, pulling out indicators, checking threat intelligence, and writing clear investigation reports and a response playbook.

## Objectives
- Look closely at suspicious email samples without putting live systems at risk.
- Trace mail headers and check SPF, DKIM, and DMARC results.
- Spot common phishing lures, urgency tricks, and deceptive links.
- Pull out clean Indicators of Compromise (IOCs) like domains, URLs, IPs, and sender addresses.
- Check indicators on threat intelligence sites and make sense of what results mean (and what missing results mean).
- Write structured investigation reports for each case.
- Put together a practical phishing incident response playbook for future triage.

## Tools Used
- **Google Admin Toolbox Messageheader** – Reading and tracing `Received` hops and authentication headers.
- **VirusTotal** – Checking reputation, detections, and vendor notes for URLs, domains, and IPs.
- **PhishTank** – Checking community phishing records for suspicious URLs.
- **MXToolbox** – Checking live MX, SPF, and DMARC records and domain/IP status.
- **CyberChef** – Decoding Base64 and quoted-printable text and inspecting link structure safely.
- **GitHub** – Keeping case notes, reports, spreadsheets, and playbook files organized in one place.

## Investigation Methodology
1. **Email Sample Collection** – Gather the sample `.eml` files or raw message data safely before inspecting anything.
2. **Email Header Analysis** – Trace the sending path, check `From` vs. `Reply-To` / `Return-Path`, and review SPF, DKIM, and DMARC.
3. **Email Content Analysis** – Decode encoded HTML/text parts if needed and check for social engineering lures, odd formatting, or urgency.
4. **IOC Extraction** – Collect URLs, domains, IPs, and sender details, and defang links/domains before recording them.
5. **Threat Intelligence Investigation** – Look up indicators on VirusTotal, PhishTank, and MXToolbox and note both hits and gaps.
6. **URL and Attachment Analysis** – Watch for tracking parameters, redirects, `@` host-confusion tricks, or risky files without opening them directly.
7. **Incident Classification** – Decide whether the email is benign, suspicious, or malicious and judge its severity and scope.
8. **Incident Response Documentation** – Record findings, recommended containment/escalation steps, and any investigation limits in a report.

## Project Deliverables
- Five case investigation reports (`CASE-001` through `CASE-005`).
- Email header and authentication review notes.
- Consolidated IOC tracking spreadsheet.
- Threat intelligence lookup findings across the cases.
- Phishing email incident response playbook.

## Key Learning Outcomes
- How SPF, DKIM, and DMARC work in practice—and why a passing check or a missing PhishTank entry doesn't automatically make an email safe.
- How attackers use throwaway domains, malformed sender addresses, encoded HTML, tracking strings, and `@` host-confusion tricks.
- How to pivot from plain-text or linkless emails to header IPs and domains when there are no URLs in the body.
- How to write concise, evidence-based case reports and know when containment or L2/L3 escalation is needed.

## Disclaimer
This project is strictly for cybersecurity learning, portfolio building, and defensive analysis. Samples were handled safely without running suspicious files or opening live malicious links directly in a browser, and indicators in my notes are defanged (`hxxp`, `[.]`) to prevent accidental clicks.
