# Case 005 – Threat Intelligence Investigation

## VirusTotal
- **Investigated URL**: hxxps://hotmail[.]com-desenrolabrasil459947118@67[.]186[.]202[.]64[.]host[.]secureserver[.]net/br/?email=phishing@pot 
- **Detection Ratio**: 0/93
- **Domain Reputation**: clean 

## PhishTank
- **URL**: hxxps://hotmail[.]com-desenrolabrasil459947118@67[.]186[.]202[.]64[.]host[.]secureserver[.]net/br/?email=phishing@pot
- **Reported Status**: Not Reported / Not Found ("Nothing known about this URL") 
- **Verification Status**: Unverified / not found,

## MXToolbox
- **Sender Domain**: `desenrolabrasil640146044` (from `From: Notificacao Desenrola Brasil <consultardebitos@desenrolabrasil640146044>`)
- **MX Record**: No server / MX record found (`desenrolabrasil640146044` is a malformed/non-existent domain lacking a valid TLD, confirming a forged `From` header)
- **SPF**: No SPF record found (Domain does not exist in public DNS; message was relayed via external IP `172.104.112.46`)
- **DMARC**: No DMARC record found (Non-existent/unregistered sender domain with no DNS records)


## Overall Threat Intelligence Assessment
Case 005 impersonates Brazil's "Desenrola Brasil 2026 - GOV BR" program with an urgency deadline ("ATÉ 04 DE SETEMBRO DE 2026"), up to "90% OFF" CPF debt-clearance claims, and a `CONSULTAR CPF` button that embeds a classic `@` host-confusion trick (`hotmail.com-desenrolabrasil459947118@67.186.202.64.host.secureserver.net/br/?email=phishing@pot`). Anything before `@` acts as a fake userinfo label designed to trick users into seeing `hotmail.com` and `desenrolabrasil`, while the actual destination host is `67.186.202.64.host.secureserver.net` with the recipient's address pre-populated in `?email=phishing@pot`, and the `From` address (`consultardebitos@desenrolabrasil640146044`) lacks a valid top-level domain. Combining the `@` URL obfuscation, Brazilian government/debt-relief impersonation, and suspicious sender/hosting infrastructure, I'm treating Case 005 as a malicious credential/CPF/PII harvesting phishing attempt, quarantining the message, and blocking `67.186.202.64.host.secureserver.net`, sending IP `172.104.112.46`, and the sender.

## Evidence
