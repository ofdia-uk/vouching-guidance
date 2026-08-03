> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Versions

How publication versions sit side by side in this repository.

| Version | Folder | Status | Published |
| --- | --- | --- | --- |
| 1.0 | [`vouching-1.0/`](vouching-1.0/README.md) | **In force.** The current published version | [GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release), updated 6 March 2026 |
| 0.4 | Not held here | Superseded. The most recent non-numbered version, titled *How to accept a vouch as evidence of someone’s identity* | [GOV.UK](https://www.gov.uk/government/publications/how-to-accept-a-vouch-as-evidence-of-someones-identity) |
| Echo | In development in [`echo-development/`](echo-development/README.md) | **Not published.** Proposals only | — |

## The rule

**Versions are sibling top-level folders. A published version is never edited in place to become the next one.**

This keeps links to earlier versions stable, keeps diffs meaningful, and avoids reorganising the repository every time something is published.

## When Echo is published

1. Create a new sibling folder, `vouching-echo/` — or the number it is actually published as.
2. Transcribe the published text into it, verbatim, with the same file split and navigation.
3. Leave `vouching-1.0/` exactly as it is. Links to it stay valid.
4. Update this table, the repository home page and [`CHANGELOG.md`](CHANGELOG.md) with a `[publication]` entry.
5. Reset or archive the `echo-development/` areas for whatever comes next, keeping the decision records — the reasoning is the most valuable thing this repository produces.

The reason for sibling folders rather than editing in place is **certification**. Services are certified against specific versions, and someone certified against 1.0 needs 1.0 to still be readable, at the same path, after Echo lands.

## Version notes in the text

Each version's own validity statement is reproduced in its `00-version-and-certification-validity-notes.md` file. That is the authoritative statement of what the version applies to — this page is only a map.

---

**Repository navigation**

[Repository home](README.md) · [Changelog](CHANGELOG.md) · [Publication route](PUBLICATION-ROUTE.md) · [vouching guidance 1.0 reference text](vouching-1.0/README.md)
