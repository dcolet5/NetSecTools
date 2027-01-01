# NetSecTools

I build [**netsectools.com**](https://netsectools.com): free security and network tools you can use without an account.

[![Security audit](https://netsectools.com/api/badge?domain=netsectools.com&type=audit)](https://netsectools.com/domain-audit/?domain=netsectools.com)
[![Security headers](https://netsectools.com/api/badge?domain=netsectools.com&type=headers)](https://netsectools.com/security-headers-checker/?domain=netsectools.com)
[![Email security](https://netsectools.com/api/badge?domain=netsectools.com&type=email)](https://netsectools.com/email-security-checker/?domain=netsectools.com)

[![Domain audit of netsectools.com with grade A and the result of each check](netsectools-audit.png)](https://netsectools.com/domain-audit/)

## What you can do with it

| I want to… | Tool |
| --- | --- |
| Check the security of a domain in one scan | [Full Domain Security Audit](https://netsectools.com/domain-audit/) |
| See if someone can send email as my domain | [Email Security Checker](https://netsectools.com/email-security-checker/) |
| Read a DMARC report without uploading it | [DMARC Report Reader](https://netsectools.com/dmarc-report-reader/) |
| Look at a suspicious link before opening it | [Suspicious URL Analyzer](https://netsectools.com/suspicious-url-analyzer/) |
| Decode a JWT and find weak settings | [JWT Decoder](https://netsectools.com/jwt-decoder/) |
| Know which vulnerabilities are being exploited now | [Exploited This Week](https://netsectools.com/exploited-this-week/) |

There are 64 tools in total, plus [step-by-step guides](https://netsectools.com/blog/).

## How it is built

- **Private by design.** 41 tools run entirely in your browser, so what you type never leaves your device. No cookies, no ads.
- **Honest results.** If a check cannot be completed, the audit says so instead of counting it as a failure.
- **Small stack.** Astro and TypeScript, with Cloudflare Pages Functions for the checks a browser cannot make.
- **Tested.** Automated tests run on every change before it goes live.

The website's source code is private. The badges are public.

## Add a security badge to your README

[**netsectools-badges**](https://github.com/dcolet5/netsectools-badges) shows how to add live badges like the ones above for your own domain, and includes a GitHub Action that fails CI when the grade drops.

## Contact

Found a bug or missing a tool? [Open an issue](https://github.com/dcolet5/NetSecTools/issues/new/choose).

Issues are public, so do not post passwords, tokens or private data. For anything private, or a security problem in the site, [write to me here](https://netsectools.com/contact/).
