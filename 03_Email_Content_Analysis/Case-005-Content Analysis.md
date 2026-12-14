# Case 005 – Email Content Analysis

## Email Overview
- Subject: Condições para renegociação de débitos disponíveis - ID: 218337801 (decoded from UTF-8 `=?utf-8?b?Q29uZGnDp8O1ZXMgcGFyYSByZW5lZ29jaWHDp8OjbyBkZSBkw6liaXRv?= =?utf-8?q?s_dispon=C3=ADveis?= - ID: 218337801`)
- Sender: Notificacao Desenrola Brasil <consultardebitos@desenrolabrasil640146044> (Reply-To: suporte@notificacoes; List-Unsubscribe: unsubscribe@notificacoes)
- Claimed Organization: Desenrola Brasil 2026 - GOV BR (impersonating/referencing the Brazilian debt-renegotiation initiative and Brazilian government/GOV BR branding)
- Email Purpose: Lure the recipient into clicking the "CONSULTAR CPF" call-to-action link to check supposed debt-renegotiation offers with up to "90% OFF" before a stated deadline, exposing the victim to PII/CPF harvesting, credential/financial theft, or malicious landing pages.

## Suspicious Indicators
- Urgent language: Yes — displays a prominent deadline banner ("⏳ ATÉ 04 DE SETEMBRO DE 2026" / Until September 4, 2026) and frames immediate action as needed so CPF restrictions or collection notices don't hold the recipient back.
- Unusual grammar: Minor/mostly fluent Portuguese marketing copy, but includes awkward/malformed sender and reply-to addresses lacking valid TLDs (`desenrolabrasil640146044`, `suporte@notificacoes`, `unsubscribe@notificacoes`) and injects the raw recipient placeholder (`phishing@pot.`) into the greeting and query string (`?email=phishing@pot`).
- Brand impersonation: Yes — impersonates "Desenrola Brasil 2026" and "GOV BR" using Brazilian flag/national palette colors (blue, yellow, green) and official-sounding protocol/ID numbers (`ID: 218337801`, `Protocolo de atendimento: 459947118`).
- Suspicious sender: Yes — `From` and `Return-Path` use `consultardebitos@desenrolabrasil640146044` (no valid domain TLD, `spf=none`, `dkim=none`, `dmarc=none`), `Reply-To` points to `suporte@notificacoes` (incomplete domain), and the message was sent directly from `[172.104.112.46]` using `Custom Mailer v1.0`.
- URL mismatch: Yes — the button displays "CONSULTAR CPF" (implying an official Desenrola Brasil / GOV BR portal), while the `href` points to `https://hotmail.com-desenrolabrasil459947118@67.186.202.64.host.secureserver.net/br/?email=phishing@pot`, using an `@` userinfo trick with `hotmail.com-desenrolabrasil459947118` ahead of `67.186.202.64.host.secureserver.net` and leaking the recipient address in `?email=phishing@pot`.
- Unexpected attachments: None observed in the provided HTML email source.

## Social Engineering Techniques
- Fear / urgency: Moderate to high — uses a hard cutoff date ("ATÉ 04 DE SETEMBRO DE 2026") and claims about negative credit/CPF impacts ("Não deixe o CPF Negativado travar a sua vida" / "Fim das Cobranças") to prompt immediate action.
- Account suspension threat: No — focuses on credit/CPF restrictions and debt collection pressure rather than email/account suspension.
- Credential harvesting attempt: Likely downstream — a "CONSULTAR CPF" flow tied to debt renegotiation and `?email=phishing@pot` typically prompts victims to enter sensitive identifiers (such as CPF, full name, date of birth, contact info, or login/payment details) on a lookalike or hosted page.
- Financial pressure: Yes — leverages debt relief and steep discount bait ("até 90% de desconto" / "até 90% OFF") alongside promises of credit recovery and ending collection calls.

## Findings
Case 005 is a well-crafted **lure using high-pressure financial/CPF bait and classic URL deception**. Even though the HTML layout looks polished and mimics official colors and protocol numbers, the technical indicators give it away: `spf=none`, `dkim=none`, and `dmarc=none` from IP `172.104.112.46` (`X-Mailer: Custom Mailer v1.0`), malformed sender/reply-to addresses without proper TLDs (`desenrolabrasil640146044`, `suporte@notificacoes`), and a deceptive link (`hotmail.com-desenrolabrasil459947118@67.186.202.64.host.secureserver.net/br/?email=phishing@pot`) that embeds the victim's email address in the URL query string and uses an `@` host-confusion trick pointing to a `secureserver.net` host. Outlook flagged it with `SCL: 6` and routed it to Junk.

## Conclusion
Based on the available header and HTML body evidence, the email content is **Malicious** (brand-impersonation phishing / PII & data-harvesting lure). The combination of `spf=none`/`dkim=none`/`dmarc=none`, invalid/malformed sender and reply-to domains, GOV BR / Desenrola Brasil impersonation, urgency deadline, email parameter leakage (`?email=phishing@pot`), and `@`-trick URL pointing to `67.186.202.64.host.secureserver.net` makes it a clear malicious phishing lure. Block the sending IP (`172.104.112.46`) and target URL/host (`67.186.202.64.host.secureserver.net`), record the indicators, and do not visit the link.
