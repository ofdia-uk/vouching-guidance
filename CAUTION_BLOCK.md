> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# Caution block

The standard caution text applied to the top of every Markdown file in this repository. Stored here as the single source.

```markdown
> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).
```

Applied by [`supporting-material/scripts/update_caution_block.py`](supporting-material/scripts/update_caution_block.py) and enforced by [`.github/workflows/caution-block.yml`](.github/workflows/caution-block.yml).

The text lives in three places and all three must agree or CI will fail. See [`supporting-material/README.md`](supporting-material/README.md).

> [!NOTE]
> This text states that the repository is private. If it is ever made public, rewrite the text first.

---

**Repository navigation**

[Repository home](README.md) · [Supporting material](supporting-material/README.md) · [Architecture](ARCHITECTURE.md)
