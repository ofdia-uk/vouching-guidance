> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Supporting material

Helper scripts and derived artefacts. **Nothing here is part of any publication.**

## Scripts

| Script | What it does |
| --- | --- |
| [`scripts/update_caution_block.py`](scripts/update_caution_block.py) | Applies the caution block from [`CAUTION_BLOCK.md`](../CAUTION_BLOCK.md) to the top of every Markdown file. Idempotent. |
| [`scripts/check_links.py`](scripts/check_links.py) | Checks that every relative Markdown link resolves to a file that exists. |

## Running them

```bash
python supporting-material/scripts/update_caution_block.py
python supporting-material/scripts/check_links.py
```

Both need Python 3.9 or later and no third-party packages.

`update_caution_block.py` also runs as a manually triggered GitHub Action, **Update caution block**, which opens a pull request with the result rather than committing to `main` directly. `check_links.py` runs on every pull request.

## Changing the caution text

The caution text lives in three places and all three must agree or CI will fail:

1. `CAUTION_TEXT` in `scripts/update_caution_block.py`
2. [`CAUTION_BLOCK.md`](../CAUTION_BLOCK.md)
3. `EXPECTED_LINE2` in `.github/workflows/caution-block.yml`

Change all three in the same pull request, then run the script. The redundancy is deliberate: the caution block is the repository's one content invariant, so changing it should be a conscious act rather than something that happens by accident.

> [!NOTE]
> If this repository is ever made public, the caution text must be rewritten first — it currently states that the repository is private.

---

**Repository navigation**

[Repository home](../README.md) · [Caution block](../CAUTION_BLOCK.md)
