> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Known issues

Items maintainers have already identified. Please check here before raising an issue — it saves everyone a round trip.

## Typographical artefacts reproduced verbatim

These appear in the GOV.UK publication and are reproduced exactly. **Do not correct them in this repository** — correcting them would break verbatim reproduction. They are recorded here so contributors do not repeatedly report them, and so they can be fixed properly in Echo.

| Where | What GOV.UK shows | Note |
| --- | --- | --- |
| [1.1.a](vouching-1.0/part-1/01-what-is-a-vouch.md) | `1 .1.a. Some processes…` | Stray space inside the paragraph reference. |
| [4.a](vouching-1.0/part-2/04-who-can-vouch-for-someones-identity.md) | Bracket opened before "Ineligibility to vouch" is not closed before the semicolon | Unclosed parenthesis. |
| [4.e](vouching-1.0/part-2/04-who-can-vouch-for-someones-identity.md) | Two different paragraphs are both numbered `4.e` | One precedes the school example, one follows it. Both reproduced. Echo must renumber. |
| [4.2.a](vouching-1.0/part-2/04-who-can-vouch-for-someones-identity.md) | `4.2.a Some people cannot…` | Missing full stop after the paragraph letter. |
| [5.b](vouching-1.0/part-3/05-storing-the-outcome-of-a-vouch.md) | Bracket opened before the cross-reference to 3.j is not closed before the semicolon | Unclosed parenthesis. |
| [0.c](vouching-1.0/00-version-and-certification-validity-notes.md) | `…and is, from the date of this publication, is to be considered…` | Duplicated verb. |
| [0.a](vouching-1.0/00-version-and-certification-validity-notes.md) | `valid from [date of final publication]` | Unfilled placeholder left in the pre-release text. |

The duplicated `4.e` is the most consequential of these: it means one paragraph of the guidance has no unique citation. Tracked under [area 04](echo-development/04-who-can-vouch/README.md); the rest under [area 00](echo-development/00-scope-and-status/README.md).

## Link handling

| Item | Note |
| --- | --- |
| Internal cross-references | GOV.UK links such as `#section-8` are repointed at the matching file in this repository. Wording is unchanged. See [ARCHITECTURE.md](ARCHITECTURE.md). |

## Substantive matters noted but not yet raised as issues

These are content observations from transcription, parked here so they are not lost. Each should become a proper issue in the relevant development area.

| Observation | Area |
| --- | --- |
| 5.b requires the vouchee's address "where the vouchee has an address", acknowledging that some will not — but nothing else in the guidance addresses what changes for those people. | [05](echo-development/05-storing-vouch-outcomes/README.md) |
| 4.1.b requires the voucher be "comfortable" vouching, which is not obviously assessable in certification. | [04](echo-development/04-who-can-vouch/README.md) |
| The positions of authority list closely resembles the passport countersignatory list. If it was derived from it, that derivation should be stated and tested rather than inherited. | [08](echo-development/08-positions-of-authority/README.md) |
| 2.2.c permits a creator to treat itself as an authoritative source for validity, so the same organisation issues and validates the outcome. | [02](echo-development/02-using-a-vouch-in-the-gpg45-checks/README.md) |
| The six-month window at 7.d has no stated basis in the text. | [07](echo-development/07-accepting-vouch-outcomes/README.md) |
| 3.e explicitly sets no user-need rules beyond the trust framework, despite 1.d framing the whole document around excluded users. | [03](echo-development/03-creating-a-vouch/README.md) |

## Open questions for maintainers

| Item | Status |
| --- | --- |
| Whether the Part groupings in `vouching-1.0/` are the most useful split | Open |
| Whether the title — "How to *create* a vouch" — still fits, given sections 6 and 7 cover sharing and accepting | Open, tracked under area 00 |
| Whether a rendered site should be added, and how it would carry the caution block | Deliberately deferred — see ARCHITECTURE.md |

## Reporting something not listed here

Use the templates in [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/). See [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

**Repository navigation**

[Repository home](README.md) · [Contributing](CONTRIBUTING.md) · [Echo development](echo-development/README.md) · [Changelog](CHANGELOG.md)
