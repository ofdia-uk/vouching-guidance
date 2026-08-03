> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# From this repository to GOV.UK

What happens to work agreed here, and what a merge does and does not mean.

## The short version

**A merge in this repository records that a group agreed something. It does not make it policy.**

Everything here is preparatory. The published guidance changes only when OfDIA publishes a new version on GOV.UK, after internal checks this repository is not part of.

## The stages

### 1. Question

Someone raises an issue: a policy question, an implementation problem, or evidence that unsettles a current requirement. It is triaged to a [development area](echo-development/README.md) and recorded under **Questions for Echo**.

*Output: a question anyone can see, in a place where it will not be lost.*

### 2. Evidence

Contributors add sources to the area's **Evidence and standards to examine** table, with dates and limitations. Some questions dissolve at this stage because the evidence answers them.

*Output: a shared factual basis, and a visible record of what we do not know.*

### 3. Options

Realistic approaches are written up neutrally under **Options**, with consequences. An option appearing here does not mean it is favoured, and options that were rejected stay on the page — the reasoning matters as much as the outcome.

*Output: the decision space, made explicit.*

### 4. Decision

OfDIA takes a direction and records it under **Decision record**, linked to the issue or pull request that settled it. Stakeholders inform this; they do not vote on it. Recorded disagreement stays recorded.

*Output: a direction, with a traceable reason.*

### 5. Draft wording

Wording is drafted under **Working draft**, in the same paragraph-numbered style as the published text so it diffs cleanly against the 1.0 reference.

*Output: text that could be published, but has not been checked.*

### 6. Internal checks — outside this repository

This is where the repository's job ends. Before anything is published, the draft goes through OfDIA's internal process. Depending on the change, that can include:

- policy clearance within DSIT;
- legal review;
- consistency review against the trust framework, GPG 45 and the other guidance in the family;
- accessibility and GOV.UK content standards review;
- ministerial or senior clearance where the change warrants it; and
- any consultation required before publication.

Stakeholders are not part of these checks. Drafts can and do change during them.

### 7. Publication

OfDIA publishes on GOV.UK. At that point — and only at that point — the new version is the guidance.

### 8. Back into the repository

The published text is transcribed into a **new sibling folder** (`vouching-echo/` or whatever version number it is published as), verbatim. `vouching-1.0/` is left untouched so links to it stay valid. See [`VERSIONS.md`](VERSIONS.md).

*Output: the cycle can start again against a new baseline.*

## What this means for you

| You might assume | Actually |
| --- | --- |
| "My change was merged, so it's policy" | It is recorded. Stages 6 and 7 have not happened. |
| "The working draft is the new guidance" | It is a proposal. It may change substantially or be dropped. |
| "Consensus here decides it" | OfDIA decides. Consensus is evidence, not authority. |
| "My objection was overruled, so it's gone" | It stays in the record and travels with the draft into internal checks. |
| "I can quote this to a client or in a bid" | No. The repository is private and nothing in it is agreed policy. |

## Timescales

Deliberately not stated here. Publication timing depends on clearances outside OfDIA's control, and a date in this file would be wrong within a month. Maintainers will tell you what is known when it is known.

## The one thing to remember

If you take a draft from this repository and act on it before it is published, you are acting on something that has not been checked. Wait for GOV.UK.

---

**Repository navigation**

[Repository home](README.md) · [Stakeholders](STAKEHOLDERS.md) · [Versions](VERSIONS.md) · [Architecture](ARCHITECTURE.md)
