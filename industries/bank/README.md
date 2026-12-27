# Larkwater Bank: lending, payments, open banking and security

A fictional Canadian bank in ArchiMate 3.2. The model follows three value streams from driver to cloud region:
an unsecured personal loan from application to funded, an instant payment from instruction to confirmed, and account data
from a partner's request to the customer's review. Fraud control and cyber security run across all three.

[Showcase page](https://snegi26.github.io/archimate-industry-models/bank/) · [Model file (Open Exchange XML)](dist/larkwater-bank-archimate.xml) · [View images](dist/views)

> Larkwater Bank is fictional. Figures, targets and retention periods are sample values, not legal advice.

384 elements · 677 relationships · 31 views · 10 segments · 15 decisions · 8 work packages · 3 plateaus

| Payment journey, layer by layer | Fraud decision before a payment is sent |
| --- | --- |
| ![Payment journey](dist/views/payment-journey.png) | ![Fraud decision](dist/views/fraud-check.png) |
| **Loan journey, layer by layer** | **Payments and fraud: rule, requirement, control** |
| ![Loan journey](dist/views/journey.png) | ![Payments compliance](dist/views/fraud-compliance.png) |
| **What is checked before a partner receives data** | **Threat, requirement, control, and what it protects** |
| ![Partner access](dist/views/partner-access.png) | ![Threats and controls](dist/views/threats.png) |

## Design choices

- **BIAN service domains are modelled as business functions** that realise capabilities. This
  is a choice made for this model: it keeps the bank's own capability map separate from the industry reference model.
- **Speed against proof.** Policy rules are versioned apart from the scoring model, and each decision is written to
  write-once storage with its inputs, versions and reasons.
- **The core is replaced progressively.** New loans open on a cloud ledger while the legacy core keeps existing ones.
- **Check before the irrevocable step.** A Real-Time Rail payment is final, so the payee check, the fraud decision and
  the funds reservation all come before it is sent.
- **Ask, never resend.** When the rail's reply is lost, the gateway asks for the payment's status, so one instruction
  cannot be paid twice.
- **Fraud first, then instant payments.** The fraud engine goes live in the 2027 plateau, ahead of the 2028 payments.
- **Partners read a copy.** One gateway checks the partner, the token and the consent on every call. Open banking stays
  read-only until the law allows partner payments, which will then use the bank's own payment path and fraud decision.
- **Security is linked to payments and fraud.** Sign-in and security alerts feed the fraud decision, and a cyber incident
  opens fraud cases for the customers affected.
- **Threats are modelled as assessments.** Each one leads to a requirement, a control and the part of the bank it protects.

## Reference check (26 and 27 December 2026)

| Reference | What was confirmed | Limit |
| --- | --- | --- |
| BIAN Service Landscape | 14.0 is current (February 2026). Its release notes name Consumer Loan and Position Keeping, and rename Payment Initiation to Payment Order Initiation. They add Payment Orchestration, Payment Confirmation, Payment Settlement and Payee Management, and rename Payment Rail Operations to Payment Rail. | They also add Customer Consent and Partner Management. The other 18 names come from the public 10.0 landscape. 14.0's notes do not list them as removed, but 11.0 to 13.0 were not checked, and the 14.0 portal needs registration. The notes do not define the payment domains, so their descriptions here are this model's reading. Each service domain carries a `BIAN evidence` property. |
| OSFI E-23, E-21, B-13 | E-23 takes effect on 1 May 2027 and covers AI and machine learning. Full adherence to E-21 was expected by 1 September 2026. B-13 has applied since 1 January 2024. | B-13 was read in a law firm summary. |
| Criminal rate of interest | 35% APR since 1 January 2025. | Exemptions for some commercial, pawn and payday loans are not modelled. |
| Consumer protection (SOR/2021-181) | Information box, APR and disclosure statement for fixed-rate loans. | Section numbers are not cited in the model. |
| PCMLTFA identity rules | Verify account holders before the first transaction other than an initial deposit. | Exceptions are not modelled. |
| Quebec Law 25, section 12.1 | Notice, explanation and human review for fully automated decisions. | Read in a secondary source. |
| Consumer-driven banking | The Act received royal assent on 26 March 2026. The regulations proposed in June 2026 cover consent renewal every 12 months, five-year records, 99.5% availability and a registry check. The first phase is read-only. | No final regulations were found, so they are modelled as a rule to watch. |
| FAPI 2.0 | Chosen by the Bank of Canada on 11 December 2026. The profile requires access tokens tied to the client. | Bank of Canada guidance has not been published yet. |
| OSFI incident reporting advisory | Incidents are reported within 24 hours, or sooner if possible. | OSFI's separate testing framework (I-CRT) applies to systemically important banks, so it is not modelled. |
| Post-quantum cryptography | OSFI's December 2026 letter asks institutions to speed up migration and to use solutions that can be replaced quickly. | It sets no dates. |
| Critical Cyber Systems Protection Act | Assented to in June 2026 and not in force. Incident reports would be due within 72 hours at most. | A law firm summary lists banking systems under OSFI. The schedule itself was not read. |
| Real-Time Rail | Reported live in November 2026 with an initial CAD 100,000 limit. | Participation is still growing, so ADR-005 keeps a fallback. |
| Real-Time Rail messages | pacs.008 for the payment, pacs.002 for its status and pacs.028 for a status request. | Read in a secondary source. |
| RTR Rule 13, fraud management | In effect since 24 August 2026: confirmation of payee, a fraud assessment before each payment, and sharing of fraud data. The payer may go on after a payee mismatch. | Detailed thresholds are in a manual that was not read. |
| Consumer-targeted fraud, Bank Act | Bill C-15 received royal assent on 26 March 2026. Regulations proposed in June 2026 would apply from 1 July 2027. | Not in force. No final regulations were found. Both were read in law firm summaries. |
| Suspicious transaction reports | Due as soon as practicable, with no monetary threshold, and attempted transactions count. | Reports on international transfers are out of scope because the payments modelled are domestic. |

Links are in the Sources section of the showcase page.

## Not modelled yet

Partner-initiated payments; deposit products, mortgages, collections, treasury and markets; loan servicing after funding; international and high-value
payments; card fraud; architecture contracts and change requests, which the airline model shows.

## Build

    python framework/build.py industries/bank --xsd path/to/xsd

See the [framework guide](../../framework/README.md) for validation and image rendering.
