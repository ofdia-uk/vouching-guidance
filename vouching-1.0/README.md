> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Vouching guidance (1.0) — reference text

This folder holds the **1.0 publication** of *How to create a vouch as evidence of someone’s identity*, split into one Markdown file per main numbered section.

The wording here is reproduced **verbatim** from the GOV.UK publication. It is the fixed baseline that the Echo development work is measured against, so it does not change except to correct a transcription error against GOV.UK.

- Authoritative publication: [How to create a vouch as evidence of someone’s identity (1.0)](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release)
- Publication landing page: [GOV.UK collection page](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0)
- Maintained by: [Office for Digital Identities and Attributes (OfDIA)](https://www.gov.uk/government/organisations/office-for-digital-identities-and-attributes)

> [!NOTE]
> The Parts below are a **repository grouping** to aid navigation. The GOV.UK publication is a flat run of sections 0 to 8 and does not use Parts. Section numbering, anchors and paragraph references match GOV.UK exactly.

## Version notes

- [0. Version and certification validity notes](00-version-and-certification-validity-notes.md)

## Part 1 — What a vouch is and how it is used

Definitions, what a vouch is not, and how a vouch maps onto the GPG 45 checks.

See the [Part 1 landing page](part-1/README.md).

- [1. What is a vouch?](part-1/01-what-is-a-vouch.md) — The voucher, the vouchee, what a vouch is not, and the scope of the guidance.
- [2. How a vouch can help you check someone’s identity](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md) — Strength, validity, activity history and verification — and the one check a vouch cannot do.

## Part 2 — Creating a vouch

How a vouch is collected, and who is allowed to give one.

See the [Part 2 landing page](part-2/README.md).

- [3. Creating a vouch](part-2/03-creating-a-vouch.md) — Collection methods, security of the process, and the face-to-face and video rules.
- [4. Who can vouch for someone’s identity](part-2/04-who-can-vouch-for-someones-identity.md) — Conditions on the voucher, how long they must have known the vouchee, and ineligibility.

## Part 3 — Storing, sharing and accepting vouch outcomes

What the record must contain, what may be shared, and the limits on accepting someone else’s vouch.

See the [Part 3 landing page](part-3/README.md).

- [5. Storing the outcome of a vouch](part-3/05-storing-the-outcome-of-a-vouch.md) — The required contents of a vouch outcome and the declaration by the voucher.
- [6. Sharing a vouch outcome](part-3/06-sharing-a-vouch-outcome.md) — Data minimisation, expiry, and when a vouch outcome must not be shared.
- [7. Accepting a vouch outcome conducted by another organisation or service](part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md) — Checking provenance and the six-month acceptance window.

## Part 4 — Additional information

The list that decides whether a person is eligible to vouch at all.

See the [Part 4 landing page](part-4/README.md).

- [8. Appendix: Positions of authority](part-4/08-appendix-positions-of-authority.md) — The closed list of positions of authority, and how retirement is treated.

## Quick reference: the scoring limits

These come up constantly in the development work, so they are collected here. Each links to the paragraph that sets it.

| Check | Ceiling | Where it is set |
| --- | --- | --- |
| Strength — voucher checked to medium confidence | 1 | [2.1.d](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md#section-2_1) |
| Strength — voucher checked to high or very high | 2 | [2.1.d](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md#section-2_1) |
| Validity | 2 | [2.2.d](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md#section-2_2) |
| Verification | 1 | [2.4.c and 2.4.d](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md#section-2_4) |
| Identity fraud check | Not available | [2.5.a](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md#section-2_5) |
| Acceptance window for a vouch outcome | 6 months | [7.d](part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md) |

These ceilings are set against [GPG 45](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release), so any Echo proposal that moves one has a dependency on GPG 45 and on the trust framework.

## How this maps to the development work

Every section above has a matching folder in [`echo-development/`](../echo-development/README.md) where proposed changes are worked up. The reference text stays fixed; the proposals sit alongside it.

| Reference section | Development area |
| --- | --- |
| _(cross-cutting)_ | [00-scope-and-status](../echo-development/00-scope-and-status/README.md) |
| [What a vouch is](part-1/01-what-is-a-vouch.md) | [01-what-a-vouch-is](../echo-development/01-what-a-vouch-is/README.md) |
| [Using a vouch in the GPG 45 checks](part-1/02-how-a-vouch-can-help-you-check-someones-identity.md) | [02-using-a-vouch-in-the-gpg45-checks](../echo-development/02-using-a-vouch-in-the-gpg45-checks/README.md) |
| [Creating a vouch](part-2/03-creating-a-vouch.md) | [03-creating-a-vouch](../echo-development/03-creating-a-vouch/README.md) |
| [Who can vouch](part-2/04-who-can-vouch-for-someones-identity.md) | [04-who-can-vouch](../echo-development/04-who-can-vouch/README.md) |
| [Storing vouch outcomes](part-3/05-storing-the-outcome-of-a-vouch.md) | [05-storing-vouch-outcomes](../echo-development/05-storing-vouch-outcomes/README.md) |
| [Sharing vouch outcomes](part-3/06-sharing-a-vouch-outcome.md) | [06-sharing-vouch-outcomes](../echo-development/06-sharing-vouch-outcomes/README.md) |
| [Accepting vouch outcomes](part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md) | [07-accepting-vouch-outcomes](../echo-development/07-accepting-vouch-outcomes/README.md) |
| [Positions of authority](part-4/08-appendix-positions-of-authority.md) | [08-positions-of-authority](../echo-development/08-positions-of-authority/README.md) |

## Licence

The publication text is © Crown copyright and licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

---

**Repository navigation**

[Repository home](../README.md) · [Echo development](../echo-development/README.md) · [Full publication on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release)
