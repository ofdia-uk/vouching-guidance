> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Architecture

This document records the design decisions behind the repository so future maintainers can change them deliberately rather than accidentally.

## Goals

1. Make the vouching guidance easier to **navigate, review, cite and reuse** as a set of Markdown files under version control.
2. Separate **what is published** from **what is proposed**, so neither is mistaken for the other.
3. Give invited stakeholders a **structured route** to contribute questions, evidence and objections, and leave a record of the reasoning.
4. Be unambiguous at all times that this is a **private working repository** and that the guidance in force lives on GOV.UK.
5. Work for **more than one version** side by side, without churn.

## Key decisions

### The reference text and the development work are separate trees

[`vouching-1.0/`](vouching-1.0/README.md) holds the published wording, verbatim. [`echo-development/`](echo-development/README.md) holds everything being proposed. They are siblings, not nested, and they never mix in a single file.

This is the central decision in the repository. It means:

- a diff on the reference text is always suspicious and always reviewed as such;
- a diff on a development area is normal and expected;
- a contributor can open the two side by side and see exactly what is being argued for; and
- when Echo is published, the new reference text is added as a sibling folder without disturbing either.

Rejected alternative: interleaving proposals into the published text as inline comments or admonitions. It reads well for one change and becomes unreadable at ten, and it makes "what does the guidance actually say today" impossible to answer from the repository.

### One development area per published section

Each area in `echo-development/` sits opposite exactly one section of the reference text, and uses the same six headings every time: what the guidance says now, questions, evidence, options, working draft, decision record.

The fixed shape does real work. A contributor who has read one area knows where to look in all of them; a maintainer can see at a glance which areas have evidence and which have only opinion; and the separation of **Options** from **Working draft** stops exploratory thinking being mistaken for a proposal.

### One Markdown file per main numbered section

Each main numbered section of the publication (0, 1, 2, … 8) is a standalone Markdown file. This is the granularity the guidance is cited at, and it is small enough to review in a single pull request.

Rejected alternatives:

- One file for the whole publication — diffs become unwieldy and review comments lose their anchor.
- One file per subsection — fragmentation, and it does not match how the guidance is cited.

### Parts are a repository grouping, not a publication structure

The GOV.UK publication is a flat run of sections 0 to 8. It has no Parts. This repository groups the sections into folders (`part-1/`, `part-2/`, …) purely to make navigation manageable and to give related sections a shared landing page.

This is stated on every Part landing page and on the contents page so nobody infers a structure that GOV.UK does not have. Section numbers, anchor IDs and paragraph references match GOV.UK exactly.

### Link targets are rewritten; wording is not

The published text contains links to other parts of the same publication. Because the publication is split across files here, those links are repointed at the matching file in this repository. The **wording, numbering, punctuation and paragraph lettering are unchanged**, including where GOV.UK contains a visible typo — see [`KNOWN-ISSUES.md`](KNOWN-ISSUES.md).

This is the only permitted deviation from verbatim reproduction, and it is deliberate: a mirror whose internal links are broken is worse than useless for navigation.

### The reference text is fixed; the development work is not

`vouching-1.0/` is changed only to correct a transcription error against GOV.UK. Any such change is labelled `[transcription]` in [`CHANGELOG.md`](CHANGELOG.md), must quote the GOV.UK text it is being corrected to, and needs two maintainer approvals. A [CI workflow](.github/workflows/reference-text-guard.yml) comments on any pull request that touches the folder.

Proposed changes to the *meaning* of the guidance belong in `echo-development/` and are settled through the publication process — see [`PUBLICATION-ROUTE.md`](PUBLICATION-ROUTE.md).

### The caution block is the one content invariant

Every Markdown file in the repository begins with the same three lines: `> [!CAUTION]`, the caution text, then a blank line.

```
> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).
```

This is the repository's single mechanism for making the workspace-versus-publication distinction visible on **every** file anyone might land on, including a file pasted into an email or exported to PDF. It is:

- stored once in [`CAUTION_BLOCK.md`](CAUTION_BLOCK.md);
- applied by [`supporting-material/scripts/update_caution_block.py`](supporting-material/scripts/update_caution_block.py); and
- enforced on every pull request by [`.github/workflows/caution-block.yml`](.github/workflows/caution-block.yml).

Files under `.github/` are exempt, because they are tooling rather than content.

### Every content page carries a navigation footer

Each section file ends with a navigation line offering previous, the Part contents, the publication contents, the repository home, the matching GOV.UK anchor, the matching development area, and next. Landing pages carry a shorter version.

This is generated rather than hand-written, so it cannot drift out of order. Anyone arriving at a deep link can always reach the rest of the repository without using the file tree.

### The repository is private, and says so on every page

Access is by invitation. The caution block, [`STAKEHOLDERS.md`](STAKEHOLDERS.md) and [`PUBLICATION-ROUTE.md`](PUBLICATION-ROUTE.md) all state it.

The reason is not secrecy for its own sake — it is that a partially formed proposal, read as though it were settled policy, does real damage to a market that has to plan against the published guidance. Working openly *within a group* gets the benefits of open policymaking without that cost.

If the repository is ever made public, the caution text needs rewriting first, and every **Working draft** heading needs checking for anything that would read as a commitment.

### Versions are sibling top-level folders

New publication versions are added as new sibling folders rather than replacing the existing one. This keeps links to earlier versions stable and avoids reorganising the repository each time. See [`VERSIONS.md`](VERSIONS.md).

## What is deliberately not here

- **A rendered documentation site.** The repository is readable as Markdown on GitHub, and a rendered site risks being mistaken for a publication. If one is added, it needs its own caution treatment and an explicit statement that it is not authoritative.
- **Automated text synchronisation from GOV.UK.** Tempting, but it would silently rewrite the reference text. Transcription updates are deliberate, reviewed and labelled.
- **Any personal data, in any file, issue or comment, including examples.**
- **Timescales for publication.** They depend on clearances outside OfDIA's control and would be wrong within a month.

---

**Repository navigation**

[Repository home](README.md) · [Contributing](CONTRIBUTING.md) · [Publication route](PUBLICATION-ROUTE.md) · [Versions](VERSIONS.md) · [Changelog](CHANGELOG.md)
