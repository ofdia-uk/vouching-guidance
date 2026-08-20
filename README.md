> [!CAUTION]
> This is a working draft, not government policy, and must not be relied on as such. The guidance currently in force is [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

![Office for Digital Identities and Attributes](media/ofdia-banner.png)

# Vouching guidance working draft

This repository contains a working draft of the guidance on how to create a vouch as evidence of someone's identity. The Office for Digital Identities and Attributes (OfDIA) is using this repository to develop the next version and gather feedback from people who use the guidance.

The content in this repository is not guidance. The version in force is [How to create a vouch as evidence of someone’s identity](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release) on GOV.UK. This is the only version that should be relied on or used for certification.

## Read the working draft

The working draft is in [vouching/](vouching/README.md). Each numbered section is in a separate file. Section and paragraph numbers match the published version.

[**Part 1: What a vouch is and how it is used**](vouching/part-1/README.md)
- [1. What is a vouch?](vouching/part-1/01-what-is-a-vouch.md)
- [2. How a vouch can help you check someone’s identity?](vouching/part-1/02-how-a-vouch-can-help-you-check-someones-identity.md)

[**Part 2: Creating a vouch**](vouching/part-2/README.md)
- [3. Creating a vouch](vouching/part-2/03-creating-a-vouch.md)
- [4. Who can vouch for someone’s identity?](vouching/part-2/04-who-can-vouch-for-someones-identity.md)

[**Part 3: Storing, sharing and accepting vouch outcomes**](vouching/part-3/README.md)
- [5. Storing the outcome of a vouch](vouching/part-3/05-storing-the-outcome-of-a-vouch.md)
- [6. Sharing a vouch outcome](vouching/part-3/06-sharing-a-vouch-outcome.md)
- [7. Accepting a vouch outcome conducted by another organisation or service](vouching/part-3/07-accepting-a-vouch-outcome-conducted-by-another-organisation-or-service.md)

[**Part 4: Additional information**](vouching/part-4/README.md)
- [8. Appendix: Positions of authority](vouching/part-4/08-appendix-positions-of-authority.md)

You can also read [0. Version and certification validity notes](vouching/00-version-and-certification-validity-notes.md).

## See what has changed

The first commit contains the published version 1.0 text and is tagged `published-1.0`.

You can [compare published-1.0 with main](https://github.com/ofdia-at-dsit/vouching-guidance/compare/published-1.0...main) to see all changes made to the working draft. To see changes to an individual file, open the file and select **History**.

The repository contains the working draft only. The published version remains available on GOV.UK.

## Areas where we would welcome feedback

Paragraph [1.d](vouching/part-1/01-what-is-a-vouch.md) explains that a vouch can help people who do not have photographic identity evidence, or whose identity cannot be confirmed using records held by public or private sector organisations.

Evidence about who may be excluded, and how the requirements operate in practice, will help us assess whether the guidance strikes the right balance.

We would welcome evidence about whether the guidance works for these users, including the effect of the following requirements:

1. **Positions of authority:** we use these requirements to provide a reason to trust the voucher, though we are aware the list is increasingly outdated, and would like to explore changing the list and exploring new methods to establish the requisite trust. How serious is the problem here, and what are your recommendations for changing the list or for alternative mechanisms to establish trust?
2. **Binding:** associating a photo of the vouchee with the vouch (one form of binding) enables reuse, but if there are any vulnerabilities in the binding process, it risks creation of synthetic identities. Do you think our rules go far enough to prevent this and do you have proposals to improve them? Are there alternative binding methods we should consider?
3. **Six-month acceptance window:** given the vouching process we've described still remains a low confidence process, and presents risks of synthetic identities, we've set a limit on how long the vouch can be shared for. Is this the right limit? Are there alternative / additional controls you'd suggest to prevent onward reuse of a synthetic identity?
4. **Vouch outcome:** the artefact of a vouch has been described in this guidance for the first time. Is the description of a vouch outcome workable for your service, and are their missing or challenging fields amongst those we require?

We are also exploring new guidance (either as part of this document or elsewhere) on vouching for attributes in addition to or instead of identities. We'd welcome any thoughts on where there are limitations in our current guidance in regard to attribute verification (e.g. the DOB on the vouch outcome may not be trustworthy), what opportunities you think attribute vouching could present and any particular areas of this guidance that are problematic or useful in an attribute vouching context.

## Give feedback

| If you want to | What to do |
| --- | --- |
| Report a problem, ask a question or share evidence | Open an [issue](https://github.com/ofdia-at-dsit/vouching-guidance/issues/new/choose) |
| Comment on a specific sentence | Open the file, select the line number, then select **Reference in new issue** |
| Suggest specific wording | Edit the file and open a pull request |

For most feedback, opening an issue is the best place to start. You do not need to suggest replacement wording or have previous experience of GitHub. Read [CONTRIBUTING.md](CONTRIBUTING.md) for more information.

## Before you contribute

- Content in this repository has not been agreed. A merged change records a change to the working draft. It does not mean that the change will appear in published guidance.
- Do not quote or present content from this repository as government policy, including in bids or advice to clients.
- Do not include personal data in files, issues, comments or examples.
- Different views are welcome. Explain where you think the draft is unclear, incomplete or incorrect.

## Related guidance and information

- [How to check someone's identity (GPG 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release)
- [UK digital verification services trust framework 1.0](https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0/uk-digital-verification-services-trust-framework-1-0-pre-release)
- [Office for Digital Identities and Attributes](https://www.gov.uk/government/organisations/office-for-digital-identities-and-attributes)

## Licence

The text is © Crown copyright and licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). See [LICENCE.md](LICENCE.md).
