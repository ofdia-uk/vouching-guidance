> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Contributing

Thank you for taking part. This document covers what to raise, where it belongs, and what happens next.

Read [`STAKEHOLDERS.md`](STAKEHOLDERS.md) first if you have not already — it explains why you were invited and what we're hoping you'll bring.

> [!IMPORTANT]
> A merge here records that a group agreed something. It does not make it policy. See [`PUBLICATION-ROUTE.md`](PUBLICATION-ROUTE.md).

## Routes in

| Route | Use it for | Effort |
| --- | --- | --- |
| **Issue** | A question, a piece of evidence, a problem you've spotted | Low — and this is the route we most want you to use |
| **Discussion** | Open-ended thinking that isn't yet a specific point | Low |
| **Pull request** | A specific, drafted change to a development area | Higher — not expected of most contributors |

**Most contributions should be issues.** You do not need to draft wording to be useful, and a well-described problem is worth more to us than a fix that addresses the wrong thing.

## Handling sensitive material

> [!WARNING]
> **Never put an individual's details into this repository.** Not in a file, not in an issue, not in a comment, not in a worked example, not partially redacted.
>
> This work concerns people in vulnerable circumstances — people without documents, people fleeing harm, people leaving care or custody. Git history is permanent: a deleted comment remains in the history, and a private repository can later be made public.

Bring the pattern, not the person:

- **Don't:** "A client of ours, [name], was refused because her only contact was her partner…"
- **Do:** "We see people whose only sustained relationship is with someone they live with, which 4.2.a excludes. In our intake this is a substantial minority."

Aggregate figures, described cohorts and anonymised journey maps are all welcome and all safe. If you believe a specific case is essential to make a point, speak to a maintainer before posting anything.

The same applies to commercial confidences: aggregate or anonymise rather than posting anything you would not want a competitor to read.

## Where changes belong

| You want to… | Where it goes |
| --- | --- |
| Raise a policy question | An issue, then the **Questions for Echo** heading of the relevant [development area](echo-development/README.md) |
| Offer evidence or a standard | The **Evidence and standards to examine** table of the relevant area |
| Set out an approach and its consequences | The **Options** heading — kept neutral, and rejected options stay on the page |
| Propose wording | The **Working draft** heading, once the evidence supports it |
| Record an agreed direction | The **Decision record** table, linking the issue or PR that settled it |
| Correct a transcription error against GOV.UK | `vouching-1.0/` — see below |
| Fix navigation, links or structure | Anywhere, labelled `[repo]` in the changelog |

### The reference text

[`vouching-1.0/`](vouching-1.0/README.md) reproduces the published wording verbatim. Do not edit it to improve, clarify or modernise the guidance — that is what `echo-development/` is for, and a CI workflow will comment on any pull request that touches it.

The one exception is a **transcription error**: the repository says something different from GOV.UK. To fix one:

1. Open an issue using the **Typo or correction** template.
2. Quote the GOV.UK text and the repository text side by side.
3. Link the GOV.UK anchor so a reviewer can check in one click.

Note that GOV.UK itself contains some visible typos. Those are reproduced faithfully and listed in [`KNOWN-ISSUES.md`](KNOWN-ISSUES.md) — please do not "fix" them here. They are, however, worth raising as feedback on the publication, and Echo is the opportunity to correct them properly.

## Raising a good issue

Use the templates in [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/). Whichever you pick, a reader needs:

- **the file**, as a relative path;
- **the paragraph**, using the published reference (`4.2.a`) rather than a line number;
- **what the problem is**, in your own words; and
- **what would resolve it**.

Compare:

- Weak: "The requirements around this are confusing."
- Better: "Paragraph 4.2.a sets a requirement, but we can't tell from the text how an assessor would evidence it. Two of our assessors read it differently. Suggest Echo either defines the test or moves it to a recommendation."

### On evidence

If you are offering evidence, please give its **date or version** and its **limitations**. A small sample honestly described is useful. A confident claim with no provenance is not, and it costs a maintainer time to work out which it is.

## Opening a good pull request

1. **Branch** from `main`. Name it for what it does: `evidence/passkey-testing-labs`, `question/positions-of-authority-scope`.
2. **Keep it small.** One idea per pull request. A 30-line diff gets a real review; a 300-line diff gets a rubber stamp.
3. **Keep the caution block.** It is the first three lines of every Markdown file and CI will fail without it.
4. **Explain why.** The diff already shows what changed.
5. **Link the issue** with `Closes #123`.
6. **Classify the change** using the checklist in the pull request template.

## Review expectations

| Change type | Who reviews | What they check |
| --- | --- | --- |
| `[repo]` — structure, navigation, links, tooling | Any maintainer | Nothing broke; caution blocks intact |
| `[development]` — questions, evidence, options | A maintainer | Evidence is cited and dated; options are neutral; no personal or commercial confidences |
| `[development]` — **Working draft** or **Decision record** | A maintainer plus an OfDIA policy reviewer | The proposal is distinguishable from published text; the reasoning is traceable; dependencies are named |
| `[transcription]` — reference text | Two maintainers | Character-for-character against GOV.UK |

Anything that would change the meaning of the guidance if published is escalated into the publication process rather than settled by a merge.

## Writing style

Follow the [GOV.UK style guide](https://www.gov.uk/guidance/style-guide). In particular:

- plain English, active voice, short sentences;
- British spellings and sentence case for headings;
- "must" for a requirement, "should" for a recommendation, "could" for an option — and never swap one for another casually, because in this context the difference is the whole point;
- spell out an abbreviation on first use in each file, since people arrive at files directly; and
- descriptive link text, never "click here" or a bare URL.

## Accessibility

- Every image needs alternative text.
- Tables need header rows and must not be used for layout.
- Headings must descend in order without skipping a level.
- Do not use colour, emphasis or position as the only way of conveying meaning.

Accessibility problems are always in scope for an issue, including in this repository's own navigation.

## Before you open a pull request

- [ ] Every Markdown file still starts with the caution block
- [ ] Relative links resolve — check them in the **Files changed** preview
- [ ] Headings descend in order
- [ ] No personal data, commercial confidences or credentials, including in examples
- [ ] Evidence carries a date and a note on its limitations
- [ ] The change is classified in the pull request template
- [ ] The reference text is untouched, or the change is a transcription correction quoting GOV.UK

## Code of conduct

Be civil and assume good faith. Disagree with the argument, not the person. Disagreement is the point of this repository — recorded objections travel with the draft into internal checks, so making yours clearly is a contribution, not an obstruction.

Maintainers may close or lock threads that stop being productive.

## Security

Do not raise security issues in public. See [`SECURITY.md`](SECURITY.md).

---

**Repository navigation**

[Repository home](README.md) · [Stakeholders](STAKEHOLDERS.md) · [Architecture](ARCHITECTURE.md) · [Known issues](KNOWN-ISSUES.md) · [Security](SECURITY.md)
