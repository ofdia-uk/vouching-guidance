> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Changelog

Notable changes to this repository. Based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

Every entry is classified, so a reader can tell at a glance whether a change touched published wording or only the repository around it.

| Label | Meaning |
| --- | --- |
| `[repo]` | Structure, navigation, tooling. No effect on any wording that matters. |
| `[transcription]` | A correction to `vouching-1.0/` bringing it back into line with GOV.UK. Must quote the GOV.UK text. |
| `[development]` | A change to `echo-development/` — a question, evidence, options, draft wording or a decision. |
| `[publication]` | Reserved. Used only when a new version is published on GOV.UK and added here. |

> [!IMPORTANT]
> A `[transcription]` entry means this repository was brought back into line with GOV.UK. It never means GOV.UK changed. The publication changes only through OfDIA's publication process — see [`PUBLICATION-ROUTE.md`](PUBLICATION-ROUTE.md).

## [Unreleased]

Nothing yet.

## [1.0.0] — repository established

### Added

- `[repo]` Repository created around two separate trees: a fixed reference text and a development layer.
- `[transcription]` `vouching-1.0/` transcribed from the 1.0 publication on GOV.UK (updated 6 March 2026), verbatim.
- `[repo]` Sections 0 to 8 split into one file each, grouped into 4 Parts with landing pages.
- `[repo]` Generated navigation footer on every content page: previous, Part contents, publication contents, repository home, matching GOV.UK anchor, matching development area, next.
- `[development]` `echo-development/` created with one area per published section, each using the same six headings, plus a status table on the landing page.
- `[repo]` `STAKEHOLDERS.md` — who is in the repository and what each group is being asked for.
- `[repo]` `PUBLICATION-ROUTE.md` — the eight stages from question to GOV.UK publication.
- `[repo]` `ARCHITECTURE.md`, `CONTRIBUTING.md`, `VERSIONS.md`, `CHANGELOG.md`, `KNOWN-ISSUES.md`, `LICENCE.md`, `SECURITY.md`.
- `[repo]` Issue templates: typo, clarity, structural, accessibility, broken link, policy question, evidence.
- `[repo]` Workflows: caution block integrity, caution block updater, link check, and a reference text guard that comments on any pull request touching the reference folder.
- `[repo]` `KNOWN-ISSUES.md` records typographical artefacts reproduced verbatim from GOV.UK, and substantive observations parked for triage.

---

**Repository navigation**

[Repository home](README.md) · [Versions](VERSIONS.md) · [Architecture](ARCHITECTURE.md)
