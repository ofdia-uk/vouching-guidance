> [!CAUTION]
> This is a private working repository for collaboratively developing the next version of the vouching guidance. It is not a statement of government policy and must not be relied on as such. Nothing here is published until it has been through OfDIA's internal checks and publication process. For the guidance currently in force, see [How to create a vouch as evidence of someone’s identity (1.0) on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release).

# 2. How a vouch can help you check someone’s identity

> **Reference text — do not edit.** This page reproduces the published wording of [the vouching guidance 1.0](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release) verbatim. Proposed changes belong in the `echo-development/` folder, not here. See [ARCHITECTURE.md](../../ARCHITECTURE.md) for why.

<a id="section-2"></a>

## 2. How a vouch can help you check someone’s identity

2.a. A vouch or a vouch outcome can be used as a piece of evidence to check a person’s identity in line with parts of [GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0).

2.b. It is a piece of identity evidence that can be given an associated strength and validation score, can provide evidence of an identity’s existence over time, and can support verification of a person’s identity.

2.c. A vouch cannot be used to check if an identity is at high risk of identity fraud.

<a id="section-2_1"></a>

## 2.1. A vouch as evidence of someone’s identity: the strength check

2.1.a. A vouch can be used as a source of evidence for a claimed identity. This is known as [the ‘strength check’ in GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-5). This can only be done if you create and store the vouch in accordance with this guidance, or if you accept a vouch outcome in accordance with this guidance.

2.1.b. The vouch outcome may be stored in a physical format, such as a document, or a digital format. How the vouch is stored may determine what score it is able to achieve when it is validated.

2.1.c. If a vouch is being used as evidence of someone’s identity, the strength of the vouch outcome must be assessed according to the [strength section of GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-5).

2.1.d. The maximum strength score of the vouch will depend on how well you checked the voucher’s identity. If you have checked the voucher’s identity to a medium level of confidence, it will score at most 1 for strength. If you have checked the voucher’s identity to a high or very high level of confidence, it will score at most 2 for strength. The strength score for a vouch outcome cannot be higher than score 2.

2.1.e. If you have not checked the identity of the voucher, or have only checked it to a low level of confidence according to GPG 45 (Good Practice Guide 45), you cannot use the vouch for any part of the identity checking process.

<a id="section-2_2"></a>

## 2.2. Checking a vouch is genuine or valid: the validity check

2.2.a. When a vouch is used as evidence for the purposes of [the GPG 45 (Good Practice Guide 45) strength check](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-5), you must check it is genuine or valid. This is known as [the ‘validity check’ in GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-6).

2.2.b. If you are accepting the vouch outcome as evidence under GPG 45 (Good Practice Guide 45), but not creating it, your validity check can be scored according to GPG 45 (Good Practice Guide 45) but must not be higher than 2.

2.2.c. If you are both creating a vouch outcome and validating it to create a digital identity, you must still score your validity check according to GPG 45 (Good Practice Guide 45). As the issuer of the outcome, you can treat yourself as an authoritative source to score no higher than 2.

2.2.d. The validity score must not be higher than 2.

<a id="section-2_3"></a>

## 2.3. A vouch as evidence an identity has existed over time: the activity history check

2.3.a. You can use a vouch to check the claimed identity has existed over time. This is known as [an ‘activity history check’ in GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-7).

2.3.b. The activity history score for a vouch must be determined using the activity history scoring matrix provided in GPG 45 (Good Practice Guide 45). A vouch can only be used for an activity history check if you have created and stored the vouch as described in this guidance, or if you accept a vouch outcome in accordance with this guidance.

2.3.c. You can use a vouch for an activity history check when you are using the same vouch for the purposes of the strength and validity check.

2.3.d. You can also use a vouch for an activity history check and use other evidence to meet the strength, validity, and verification checks. In this case, the vouch is only evidence that the claimed identity has existed over time, and so will not be given a strength score and must not be used for the verification check.

<a id="section-2_4"></a>

## 2.4. Checking the vouchee is who they claim to be: the verification check

2.4.a. You can use a vouch to check an identity belongs to the person who’s claiming it. This is known as [a ‘verification check’ in GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-9).

2.4.b. If you are checking someone’s identity using multiple pieces of evidence including a vouch, and another piece of evidence has a higher strength score than the vouch, your verification check must be against the higher strength evidence.

2.4.c. If you are creating a vouch according to this guidance and validating it to create a digital identity, you can rely on the process you used to create the vouch to provide the verification check. The verification score of the vouch, in this case, must be 1.

2.4.d. If you are accepting the vouch, but not creating it, you must score your verification process as usual according to GPG 45 (Good Practice Guide 45) but it must be, at most, 1. To do this, you must match the person to the details in the vouch outcome, for example, by matching them to the biometric information (such as a photograph) in the outcome, or by using knowledge-based verification to match them to the vouch outcome.

<a id="section-2_5"></a>

## 2.5. A vouch cannot be used for the identity fraud check in GPG 45 (Good Practice Guide 45)

2.5.a. You cannot use a vouch to check if the claimed identity is at high risk of identity fraud. This is known as [an ‘identity fraud check’ in GPG 45 (Good Practice Guide 45)](https://www.gov.uk/government/publications/how-to-check-someones-identity-1-0/how-to-check-someones-identity-1-0-pre-release#section-8).

2.5.b. This means that you must separately perform this check if it is necessary for the identity profile you want to achieve. If you discover a vouch is for a synthetic or stolen identity, you cannot accept it.

---

**Repository navigation**

[← Previous: 1. What is a vouch?](01-what-is-a-vouch.md) · [Part 1 contents](README.md) · [Vouching 1.0 contents](../README.md) · [Repository home](../../README.md) · [Echo development for this section](../../echo-development/02-using-a-vouch-in-the-gpg45-checks/README.md) · [This section on GOV.UK](https://www.gov.uk/government/publications/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0/how-to-create-a-vouch-as-evidence-of-someones-identity-1-0-pre-release#section-2) · [Next: 3. Creating a vouch →](../part-2/03-creating-a-vouch.md)
