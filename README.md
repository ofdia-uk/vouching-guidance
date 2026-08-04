> [!CAUTION]
> This is a working draft, not government policy, and must not be relied on as such. The guidance currently in force is [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

![Office for Digital Identities and Attributes](media/ofdia-banner.png)

# Vouching guidance — working draft

This repository holds a **working draft** of the vouching guidance — how to create a vouch as evidence of someone's identity. We are developing the next version in the open, with the people who use it and the people it is meant to serve.

> [!IMPORTANT]
> Nothing here is guidance. The version in force is [How to create a vouch as evidence of someone’s identity](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release) on GOV.UK, and that is the only version anyone should rely on or certify against.

## The text

The draft is in [`vouching/`](vouching/README.md), one file per numbered section. Section numbers and paragraph references match the published version, so you can cite `4.2.a` and everyone will know what you mean.

**[Part 1 — What a vouch is and how it is used](vouching/part-1/README.md)**

- [1. What is a vouch?](vouching/part-1/01-what-is-a-vouch.md)
- [2. How a vouch can help you check someone’s identity](vouching/part-1/02-how-a-vouch-can-help-you-check-someones-identity.md)

**[Part 2 — Creating a vouch](vouching/part-2/README.md)**

- [3. Creating a vouch](vouching/part-2/03-creating-a-vouch.md)
- [4. Who can vouch for someone’s identity](vouching/part-2/04-who-can-vouch-for-someones-identity.md)

**[Part 3 — Storing, sharing and accepting vouch outcomes](vouching/part-3/README.md)**

- [5. Storing the outcome of a vouch](vouching/part-3/05-storing-the-outcome-of-a-vouch.md)
- [6. Sharing a vouch outcome](vouching/part-3/06-sharing-a-vouch-outcome.md)
- [7. Accepting a vouch outcome conducted by another organisation or service](vouching/part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md)

**[Part 4 — Additional information](vouching/part-4/README.md)**

- [8. Appendix: Positions of authority](vouching/part-4/08-appendix-positions-of-authority.md)

Plus [0. Version and certification validity notes](vouching/00-version-and-certification-validity-notes.md).

## What has changed since publication

The first commit is the published 1.0 text, transcribed exactly, and it is tagged `published-1.0`.

To see everything that has changed since, [compare `published-1.0` with `main`](https://github.com/ofdia-at-dsit/vouching-echo-development/compare/published-1.0...main). To see what changed in one file, open it and click **History**.

That comparison is always accurate and nobody has to maintain it. It is why this repository holds the draft only, rather than a copy of the published text alongside it.

## What we would like from you

Vouching exists for a specific reason. Paragraph [1.d](vouching/part-1/01-what-is-a-vouch.md) says it plainly: a vouch is valuable for people who do not have a passport or driving licence, or who are excluded from public and private sector records.

The question we most need help with is whether the guidance actually reaches those people.

Several requirements pull against that purpose. Each is a deliberate control, not an oversight — but we would like to know whether the balance is right:

| Requirement | What it might cost |
| --- | --- |
| [Closed list of positions of authority (8.e, 8.f)](vouching/part-4/08-appendix-positions-of-authority.md) | Someone isolated from institutions may know nobody on it |
| [Family, partners and cohabitants excluded (4.2.a)](vouching/part-2/04-who-can-vouch-for-someones-identity.md) | For some people this excludes everyone who knows them |
| [Live photograph of the vouchee required (3.j)](vouching/part-2/03-creating-a-vouch.md) | Requires a device, connectivity or an appointment |
| [Six-month acceptance window (7.d)](vouching/part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md) | Penalises anyone whose circumstances change slowly |
| [No fraud check available (2.5.a)](vouching/part-1/02-how-a-vouch-can-help-you-check-someones-identity.md) | A separate check is needed, hardest for exactly this group |

**Evidence about who is actually excluded is the most useful thing you can bring us.**

## How to give feedback

| If you want to… | Do this |
| --- | --- |
| Point out a problem, ask a question, or share evidence | Open an [issue](https://github.com/ofdia-at-dsit/vouching-echo-development/issues/new/choose) |
| Comment on a specific sentence | Open the file, click the line number, then **Reference in new issue** |
| Suggest exact wording | Edit the file and open a pull request |

**An issue is the most useful thing most people can do.** You do not need to draft wording, and you do not need to know how GitHub works — see [CONTRIBUTING.md](CONTRIBUTING.md).

## Ground rules

- **Nothing here is agreed.** A merged change records a suggestion we found useful. It does not settle anything, and it does not mean the published guidance will say it.
- **Do not quote this repository** as government policy, in a bid, to a client, or anywhere else.
- **No personal data**, in any file, issue or comment, including in examples.
- Disagreement is welcome and gets recorded. Say so if you think we have this wrong.

## Related

- [How to check someone's identity (GPG 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release) — sets the checks a vouch feeds into
- [UK digital verification services trust framework 1.0](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release) — certification runs through it
- [Office for Digital Identities and Attributes](https://www.gov.uk/government/organisations/office-for-digital-identities-and-attributes) — who maintains this

## Licence

The text is © Crown copyright and licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). See [LICENCE.md](LICENCE.md).
