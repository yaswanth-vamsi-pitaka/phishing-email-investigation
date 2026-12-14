# Case 004 – Email Header Analysis

## Email Information

 **Case ID:** CASE-004
 **Email Subject:** A Jackpot Awaits – Start with a 500% Bonus
 **Sender Address:** Free Spins Frenzy `<sam.thompson@tyuigridironpicksin02.onmicrosoft.com>`
 **Recipient:** `phishing@pot`
 **Date:** August 6, 2026, at 11:41:13 PM (GMT+5:30)
 **Message-ID:** `CAD00wO-dFK3nNOi=B8bemgEHGdQHQWnju7AWsRskRayQb13btQ@mail.gmail.com`

## Authentication Results

 **SPF:** Fail (IP Unknown)
 **DKIM:** Pass (Domain Unknown)
 **DMARC:** None

## Routing Information

 **Originating IP:** `2002:a05:6820:308a:b0:6ac:a68c:c598`
 **Sending Mail Server:** `mail-oo1-f47.google.com`
 **Received Chain:**
  1. Hop 0: Sent to IPv6 `2002:a05:6820:308a:b0:6ac:a68c:c598` (11:41:14 PM, 1-second delay)
  2. Hop 1: Sent via `[Google]` `mail-oo1-f47.google.com` over `SMTP` (11:41:15 PM, 1-second delay, noted as `Originated at Gmail`)
  3. Hop 2: Sent from `AM4PEPF00027A5F.eurprd04.prod.outlook.com` to `AS4P251CA0004.outlook.office365.com` (11:41:16 PM, 1-second delay)
 **Suspicious Routing Observations:**
   The sender address uses a Microsoft domain (`tyuigridironpicksin02.onmicrosoft.com`), but the headers show it `Originated at Gmail` and traveled through Google's mail server (`mail-oo1-f47.google.com`).
   The first two hops have blank `From` fields before reaching Google's outbound server and Microsoft's receiving server, which is common when an email is relayed or spoofed from an external script.

## Investigation Findings

1. **Sender & Infrastructure Mismatch:** The display name says "Free Spins Frenzy" with a random-looking Microsoft tenant address (`sam.thompson@tyuigridironpicksin02.onmicrosoft.com`), yet the `Message-ID` (`@mail.gmail.com`) and Hop 1 confirm it actually started on Gmail infrastructure.
2. **Failed SPF & Missing DMARC:** SPF failed (`fail with IP Unknown!`) because Google's server is not authorized to send emails on behalf of that `.onmicrosoft.com` domain. Even though DKIM passed with an unknown domain, DMARC is set to `none`, leaving no policy to block unauthenticated mail.
3. **Gambling / Bonus Bait:** The subject line (*"A Jackpot Awaits – Start with a 500% Bonus"*) uses an exaggerated casino bonus offer to trick users into clicking malicious links.

## Analyst Conclusion

Based on the headers in the screenshot, this email is **highly suspicious and likely a phishing or spam campaign**. The clear mismatch between the `.onmicrosoft.com` sender address and the Gmail origin, combined with the SPF failure, lack of DMARC protection, and casino jackpot lure, strongly indicates unauthorized spoofing.

*Next Steps:* Block or quarantine the message, search email logs for other messages from `tyuigridironpicksin02.onmicrosoft.com` or matching the same subject line, and escalate to L2 if any user clicked on it.

## Evidence

![Google Messageheader analysis](../08_Screenshots_Evidence/case004_messageheader_tool.png)