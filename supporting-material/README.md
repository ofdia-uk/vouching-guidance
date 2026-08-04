> [!CAUTION]
> This is a working draft, not government policy, and must not be relied on as such. The guidance currently in force is [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Supporting material

Maintenance scripts. Not part of the draft.

| Script | What it does |
| --- | --- |
| [`scripts/update_caution_block.py`](scripts/update_caution_block.py) | Puts the caution block at the top of every page. Idempotent. |
| [`scripts/check_links.py`](scripts/check_links.py) | Checks that links to other files in this repository point at something that exists. |

Both run on every pull request. You can run them yourself if you have a checkout:

```bash
python supporting-material/scripts/update_caution_block.py
python supporting-material/scripts/check_links.py
```

## The caution block

Every page starts with these three lines:

```markdown
> [!CAUTION]
> This is a working draft, not government policy, and must not be relied on as such. The guidance currently in force is [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).
```

It's there so a page still says what it is when someone arrives from a search engine, or forwards it, or prints it.

The text lives in two places — `scripts/update_caution_block.py` and `.github/workflows/checks.yml`. Change both together or the check fails.

---

**Repository navigation**

[Repository home](../README.md)
