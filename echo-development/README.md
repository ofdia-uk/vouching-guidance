> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Echo development

This folder is where proposed changes to the vouching guidance are worked up for the **Echo** publication. It is the only part of this repository where policy thinking is drafted.

The reference text in [`vouching-1.0/`](../vouching-1.0/README.md) does not change. Each area below sits opposite one section of it, so a contributor can always see what is published today next to what is being proposed.

## The main policy question

> A vouch exists so that people without conventional identity evidence are not excluded. Does the 1.0 guidance actually reach those people — and if not, which of its controls are load-bearing and which can change?

Paragraph [1.d](../vouching-1.0/part-1/01-what-is-a-vouch.md) states the purpose plainly: a vouch is valuable for people who do not have evidence such as a passport or driving licence, or who are excluded from public and private sector records.

Several requirements pull against that purpose, and each is a legitimate control rather than an oversight. The Echo question is whether the balance is right:

| Requirement | Tension with 1.d |
| --- | --- |
| [Closed list of positions of authority (8.e, 8.f)](08-positions-of-authority/README.md) | Someone isolated from institutions may know nobody on the list. |
| [Family, partners and cohabitants excluded (4.2.a)](04-who-can-vouch/README.md) | For some people this excludes everyone who knows them. |
| [Live photograph of the vouchee required (3.j)](03-creating-a-vouch/README.md) | Requires a device, connectivity or an in-person appointment. |
| [Voucher’s identity proven to medium confidence (4.a, 3.g)](04-who-can-vouch/README.md) | Places a cost on the voucher, who has no stake in the outcome. |
| [Six-month acceptance window (7.d)](07-accepting-vouch-outcomes/README.md) | Penalises anyone whose circumstances change slowly. |
| [No fraud check available (2.5.a)](02-using-a-vouch-in-the-gpg45-checks/README.md) | A separate check is required, which is hardest for exactly this group. |

Evidence about who is actually excluded is the most valuable contribution this repository can receive.

## Development areas

| Area | Opposite section in the vouching guidance 1.0 |
| --- | --- |
| [Scope, status and cross-cutting questions](00-scope-and-status/README.md) | _Cross-cutting — no single section_ |
| [What a vouch is](01-what-a-vouch-is/README.md) | [What a vouch is](../vouching-1.0/part-1/01-what-is-a-vouch.md) |
| [Using a vouch in the GPG 45 checks](02-using-a-vouch-in-the-gpg45-checks/README.md) | [Using a vouch in the GPG 45 checks](../vouching-1.0/part-1/02-how-a-vouch-can-help-you-check-someones-identity.md) |
| [Creating a vouch](03-creating-a-vouch/README.md) | [Creating a vouch](../vouching-1.0/part-2/03-creating-a-vouch.md) |
| [Who can vouch](04-who-can-vouch/README.md) | [Who can vouch](../vouching-1.0/part-2/04-who-can-vouch-for-someones-identity.md) |
| [Storing vouch outcomes](05-storing-vouch-outcomes/README.md) | [Storing vouch outcomes](../vouching-1.0/part-3/05-storing-the-outcome-of-a-vouch.md) |
| [Sharing vouch outcomes](06-sharing-vouch-outcomes/README.md) | [Sharing vouch outcomes](../vouching-1.0/part-3/06-sharing-a-vouch-outcome.md) |
| [Accepting vouch outcomes](07-accepting-vouch-outcomes/README.md) | [Accepting vouch outcomes](../vouching-1.0/part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md) |
| [Positions of authority](08-positions-of-authority/README.md) | [Positions of authority](../vouching-1.0/part-4/08-appendix-positions-of-authority.md) |

## How each area is structured

Every area README uses the same six headings, so areas can be compared and a contributor always knows where to look.

| Heading | What belongs there |
| --- | --- |
| **What the 1.0 guidance says now** | A factual summary with links into the reference text. No opinion. |
| **Questions for Echo** | The open policy questions, phrased so they can be answered. |
| **Evidence and standards to examine** | Sources with a note on relevance, and a version or publication date. |
| **Options** | Realistic approaches and their consequences, kept neutral until a decision. |
| **Working draft** | Proposed wording, once there is enough evidence to justify it. |
| **Decision record** | The agreed direction, linked to the issue or pull request that settled it. |

Do not promote exploratory discussion into **Working draft** until it is ready for review. Anything in **Options** is explicitly not agreed.

## Dependencies outside this repository

The vouching guidance does not stand alone. Anything proposed here may have consequences elsewhere, and those need naming early.

| Dependency | Why it matters |
| --- | --- |
| GPG 45 | Sets the checks and scoring a vouch feeds into. Every ceiling in section 2 is a GPG 45 dependency. |
| The trust framework | Certification against the guidance runs through it, and 3.e defers user-need rules to it. |
| GPG 44 | Being developed in parallel in its own repository. Overlaps on recovery and re-proving identity. |
| Data protection legislation | Sections 5 and 6 defer to it directly. |

## Status at a glance

| Area | Working draft | Decision |
| --- | --- | --- |
| [Scope, status and cross-cutting questions](00-scope-and-status/README.md) | Not started | Not recorded |
| [What a vouch is](01-what-a-vouch-is/README.md) | Not started | Not recorded |
| [Using a vouch in the GPG 45 checks](02-using-a-vouch-in-the-gpg45-checks/README.md) | Not started | Not recorded |
| [Creating a vouch](03-creating-a-vouch/README.md) | Not started | Not recorded |
| [Who can vouch](04-who-can-vouch/README.md) | Not started | Not recorded |
| [Storing vouch outcomes](05-storing-vouch-outcomes/README.md) | Not started | Not recorded |
| [Sharing vouch outcomes](06-sharing-vouch-outcomes/README.md) | Not started | Not recorded |
| [Accepting vouch outcomes](07-accepting-vouch-outcomes/README.md) | Not started | Not recorded |
| [Positions of authority](08-positions-of-authority/README.md) | Not started | Not recorded |

Update this table in the same pull request that changes an area, so the landing page never goes stale.

---

**Repository navigation**

[Repository home](../README.md) · [Vouching 1.0 reference text](../vouching-1.0/README.md) · [Stakeholders](../STAKEHOLDERS.md) · [Contributing](../CONTRIBUTING.md)
