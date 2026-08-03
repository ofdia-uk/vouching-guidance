> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

![Office for Digital Identities and Attributes](media/ofdia-banner.png)

# Vouching guidance Echo development

A private, version-controlled workspace for collaboratively developing the **Echo** publication of [*How to create a vouch as evidence of someone's identity*](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release), run by the [Office for Digital Identities and Attributes (OfDIA)](https://www.gov.uk/government/organisations/office-for-digital-identities-and-attributes) with invited stakeholders.

This is open policymaking done in the open *within the group*: the questions, the evidence behind each answer, the options considered and the reasoning for the decision are all recorded here, so the eventual publication can be explained rather than just asserted.

> [!IMPORTANT]
> **A merge here is not a publication.** Work agreed in this repository goes through OfDIA's internal checks and editorial process before anything appears on GOV.UK. See [PUBLICATION-ROUTE.md](PUBLICATION-ROUTE.md).

## Start here

| If you are… | Go to |
| --- | --- |
| New to this repository | [STAKEHOLDERS.md](STAKEHOLDERS.md) — who is here and what we're asking of you |
| Looking for what the guidance says today | [Vouching guidance 1.0 contents](vouching-1.0/README.md) |
| Ready to contribute | [Echo development](echo-development/README.md), then [CONTRIBUTING.md](CONTRIBUTING.md) |
| Wondering how this reaches GOV.UK | [PUBLICATION-ROUTE.md](PUBLICATION-ROUTE.md) |
| Curious why it's laid out this way | [ARCHITECTURE.md](ARCHITECTURE.md) |

## What we are trying to work out

Vouching exists for a specific reason. Paragraph [1.d](vouching-1.0/part-1/01-what-is-a-vouch.md) says it plainly: a vouch is valuable as evidence of identity for people who do not have a passport or driving licence, or who are excluded from public and private sector records.

The headline question:

> Does the 1.0 guidance actually reach those people — and if not, which of its controls are load-bearing and which can change?

Several requirements pull against that purpose. Each is a legitimate control, not an oversight; the question is whether the balance is right. The [Echo development landing page](echo-development/README.md) sets out the tensions in full, including the closed list of positions of authority, the exclusion of family and cohabitants, the live photograph requirement, and the six-month acceptance window.

**Evidence about who is actually excluded is the most valuable contribution this repository can receive.**

## How the repository is organised

Two trees, side by side:

| Tree | What it is |
| --- | --- |
| [`vouching-1.0/`](vouching-1.0/README.md) | The published 1.0 text, verbatim. Fixed reference — never edited to improve the guidance. |
| [`echo-development/`](echo-development/README.md) | One folder per section, where proposals are worked up. All drafting happens here. |

Keeping them separate means you can always see what is published today next to what is being argued for, and a diff never mixes the two.

## The vouching guidance 1.0 at a glance

The published text runs from section 0 to section 8. This repository groups it into four Parts for navigation — the grouping is ours, the numbering and wording are GOV.UK's.

### [Part 1 — What a vouch is and how it is used](vouching-1.0/part-1/README.md)

- [1. What is a vouch?](vouching-1.0/part-1/01-what-is-a-vouch.md)
- [2. How a vouch can help you check someone's identity](vouching-1.0/part-1/02-how-a-vouch-can-help-you-check-someones-identity.md)

### [Part 2 — Creating a vouch](vouching-1.0/part-2/README.md)

- [3. Creating a vouch](vouching-1.0/part-2/03-creating-a-vouch.md)
- [4. Who can vouch for someone's identity](vouching-1.0/part-2/04-who-can-vouch-for-someones-identity.md)

### [Part 3 — Storing, sharing and accepting vouch outcomes](vouching-1.0/part-3/README.md)

- [5. Storing the outcome of a vouch](vouching-1.0/part-3/05-storing-the-outcome-of-a-vouch.md)
- [6. Sharing a vouch outcome](vouching-1.0/part-3/06-sharing-a-vouch-outcome.md)
- [7. Accepting a vouch outcome conducted by another organisation or service](vouching-1.0/part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md)

### [Part 4 — Additional information](vouching-1.0/part-4/README.md)

- [8. Appendix: Positions of authority](vouching-1.0/part-4/08-appendix-positions-of-authority.md)

Plus [0. Version and certification validity notes](vouching-1.0/00-version-and-certification-validity-notes.md).

## How to contribute

1. Read [STAKEHOLDERS.md](STAKEHOLDERS.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
2. Raise an issue — a policy question, evidence, or a problem with the text.
3. Discuss it. Most contributions should stop here; you do not need to draft wording to be useful.
4. If wording is needed, branch, edit the relevant `echo-development/` area, and open a pull request.
5. A maintainer merges once the working change is agreed. That records the state of the discussion — it does not settle policy.

> [!WARNING]
> This work concerns people in vulnerable circumstances. **Never** put an individual's details, a real case, or anything identifying into this repository — including in an issue, a comment or a worked example. Bring the pattern, not the person. See [CONTRIBUTING.md](CONTRIBUTING.md#handling-sensitive-material).

## Repository contents

| Folder or file | What it contains |
| --- | --- |
| [`vouching-1.0/`](vouching-1.0/README.md) | The published 1.0 text, verbatim. |
| [`echo-development/`](echo-development/README.md) | Proposals, evidence, options and decisions, one folder per section. |
| [`STAKEHOLDERS.md`](STAKEHOLDERS.md) | Who is in this repository, and what each group is being asked for. |
| [`PUBLICATION-ROUTE.md`](PUBLICATION-ROUTE.md) | How work here becomes a GOV.UK publication. |
| [`supporting-material/`](supporting-material/README.md) | Helper scripts. Not part of any publication. |
| [`media/`](media/README.md) | Images referenced by the repository. |
| [`CAUTION_BLOCK.md`](CAUTION_BLOCK.md) | The single source of the caution text applied to every Markdown file. |

## Governance

- [`CONTRIBUTING.md`](CONTRIBUTING.md) — how to raise issues, open pull requests and start discussions
- [`KNOWN-ISSUES.md`](KNOWN-ISSUES.md) — items already identified, including transcription notes against GOV.UK
- [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`VERSIONS.md`](VERSIONS.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`SECURITY.md`](SECURITY.md)

## Licence

Following the [GDS Way licensing manual](https://gds-way.digital.cabinet-office.gov.uk/manuals/licensing.html), this repository is dual-licensed: documentation under the Open Government Licence v3.0, code under the MIT License. See [`LICENCE.md`](LICENCE.md).

## Related reading

- [How to create a vouch as evidence of someone's identity (1.0)](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release) — the guidance in force
- [How to check someone's identity (GPG 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release) — sets the checks a vouch feeds into
- [UK digital verification services trust framework 1.0](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release)
- [OfDIA blog](https://enablingdigitalidentity.blog.gov.uk/)
