# Larkwater Bank: application to funded loan

A first slice of a fictional Canadian bank in ArchiMate 3.2. It follows one value stream, an unsecured personal
loan from application to money in the account, all the way from driver to cloud region.

[Showcase page](https://snegi26.github.io/skyarc-archimate-airline/bank/) · [Model file (Open Exchange XML)](dist/larkwater-bank-archimate.xml) · [View images](dist/views)

> Larkwater Bank is fictional. Figures, targets and retention periods are sample values, not legal advice.

155 elements · 249 relationships · 11 views · 7 segments · 5 decisions · 4 work packages · 3 plateaus

| Loan journey, layer by layer | Capabilities, BIAN service domains, components |
| --- | --- |
| ![Loan journey](dist/views/journey.png) | ![BIAN mapping](dist/views/bian.png) |
| **Rule, requirement, control** | **Credit decision, evidence and model risk** |
| ![Compliance](dist/views/compliance.png) | ![Credit decision](dist/views/decisioning.png) |

## Design choices

- **BIAN service domains are modelled as business functions** that realise capabilities. This
  is a choice made for this model: it keeps the bank's own capability map separate from the industry reference model.
- **Speed against proof.** Policy rules are versioned apart from the scoring model, and each decision is written to
  write-once storage with its inputs, versions and reasons.
- **The core is replaced progressively.** New loans open on a cloud ledger while the legacy core keeps existing ones.

## Reference check (26 December 2026)

| Reference | What was confirmed | Limit |
| --- | --- | --- |
| BIAN Service Landscape | 14.0 is current (February 2026). Its release notes name Consumer Loan and Position Keeping, and rename Payment Initiation to Payment Order Initiation. | The other nine names come from the public 10.0 landscape. 14.0's notes do not list them as removed, but 11.0 to 13.0 were not checked, and the 14.0 portal needs registration. Each service domain carries a `BIAN evidence` property. |
| OSFI E-23, E-21, B-13 | E-23 takes effect on 1 May 2027 and covers AI and machine learning. Full adherence to E-21 was expected by 1 September 2026. B-13 has applied since 1 January 2024. | B-13 was read in a law firm summary. |
| Criminal rate of interest | 35% APR since 1 January 2025. | Exemptions for some commercial, pawn and payday loans are not modelled. |
| Consumer protection (SOR/2021-181) | Information box, APR and disclosure statement for fixed-rate loans. | Section numbers are not cited in the model. |
| PCMLTFA identity rules | Verify account holders before the first transaction other than an initial deposit. | Exceptions are not modelled. |
| Quebec Law 25, section 12.1 | Notice, explanation and human review for fully automated decisions. | Read in a secondary source. |
| Consumer-driven banking | Regulations proposed in June 2026, with lending accounts in scope. | Final status not confirmed, so it is modelled as a rule to watch. |
| Real-Time Rail | Reported live in November 2026 with an initial CAD 100,000 limit. | Participation is still growing, so ADR-005 keeps a fallback. |

Links are in the Sources section of the showcase page.

## Not in this slice

Deposits, mortgages, collections, treasury and markets; loan servicing after funding; fraud beyond identity and
AML screening; architecture contracts and change requests, which the airline model shows.

## Build

    python framework/build.py industries/bank --xsd path/to/xsd

See the [framework guide](../../framework/README.md) for validation and image rendering.
