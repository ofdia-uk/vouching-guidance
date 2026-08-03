> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Security policy

## Reporting a vulnerability

**Do not report security issues through a public GitHub issue, pull request or discussion.**

Report them privately using GitHub's [private vulnerability reporting](https://github.com/ofdia-at-dsit/vouching-echo-development/security/advisories/new), or contact the Office for Digital Identities and Attributes through the routes on [GOV.UK](https://www.gov.uk/government/organisations/office-for-digital-identities-and-attributes).

Include what you found, how to reproduce it, and what you think the impact is. You will get an acknowledgement, and we will tell you what we intend to do about it.

### Personal data about vulnerable people

This repository concerns people in vulnerable circumstances. If you find anything identifying an individual — in a file, an issue, a comment or the Git history — **treat it as a security issue and report it privately**. Do not open a pull request to remove it: that leaves it in the history and draws attention to it.

Removing data from Git history requires a rewrite, which maintainers will coordinate.

## Scope

This repository contains Markdown documentation and a small amount of tooling. Relevant reports include:

- personal data, credentials or tokens committed to the repository or its history;
- commercial confidences posted by a contributor who may not have realised;
- a workflow that could be abused to alter repository contents or leak a secret;
- a dependency in `.github/workflows/` with a known vulnerability;
- content that could mislead a reader into treating this repository as published guidance; and
- **access that should have been revoked** — this repository is private and access is reviewed, but tell us if you spot someone who should no longer be here.

## Out of scope

- Vulnerabilities in GOV.UK itself — report those through [GOV.UK's own routes](https://www.gov.uk/help/report-vulnerability).
- Disagreement with the content of the published guidance. That is exactly what this repository is for — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Please do not

- Access, modify or delete data that is not yours.
- Run automated scanning that degrades the service for others.
- Publish details of an unresolved issue.
- Share the contents of this private repository outside it.

---

**Repository navigation**

[Repository home](README.md) · [Contributing](CONTRIBUTING.md) · [Stakeholders](STAKEHOLDERS.md)
