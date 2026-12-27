# Larkwater Bank: lending, payments, open banking, security, finance and HR

A fictional Canadian bank in ArchiMate 3.2. The model follows three value streams from driver to cloud region:
an unsecured personal loan from application to funded, an instant payment from instruction to confirmed, and account data
from a partner's request to the customer's review. Fraud control and cyber security run across all three.
Finance, HR and vendor management are modelled from the need down to the product, the vendor and the exit plan.

[Showcase page](https://snegi26.github.io/archimate-industry-models/bank/) · [Model file (Open Exchange XML)](dist/larkwater-bank-archimate.xml) · [Business case](dist/business-case.md) · [View images](dist/views)

> Larkwater Bank is fictional. Figures, targets and retention periods are sample values, not legal advice.

495 elements · 871 relationships · 40 views · 11 segments · 19 decisions · 11 work packages · 3 plateaus

| Payment journey, layer by layer | Fraud decision before a payment is sent |
| --- | --- |
| ![Payment journey](dist/views/payment-journey.png) | ![Fraud decision](dist/views/fraud-check.png) |
| **Loan journey, layer by layer** | **Payments and fraud: rule, requirement, control** |
| ![Loan journey](dist/views/journey.png) | ![Payments compliance](dist/views/fraud-compliance.png) |
| **What is checked before a partner receives data** | **Threat, requirement, control, and what it protects** |
| ![Partner access](dist/views/partner-access.png) | ![Threats and controls](dist/views/threats.png) |
| **From need to product, vendor and hosting** | **Vendor guideline, requirement and contract** |
| ![Need to vendor](dist/views/building-blocks.png) | ![Vendor risk](dist/views/vendor-risk.png) |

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
- **The need comes before the vendor.** Capabilities and generic applications (ABBs) name no vendor. Products (SBBs) are
  linked to them by specialization, so a new vendor replaces only the product, contract, hosting and integrations.
- **SAP for finance, Workday for HR.** They are examples of a best-of-breed choice, not advice. The price is more
  integration, so the bank owns the hub, and HR owns the worker record that drives staff access.

## Architecture maturity

WP11 raises the architecture practice from level 2 to level 4 by the end of 2029, on the nine characteristics of the
Architecture Capability Maturity Model. Four of them start at level 3, because BIAN and the regulators already give the bank
structure. Only IT security goes to level 5. The 2026 levels are estimates until an independent assessment. See
[the method and the comparison with the other two models](../../framework/MATURITY.md).

![Maturity roadmap](dist/views/maturity-roadmap.png)

## Reference check (26 and 27 December 2026)

| Reference | What was confirmed | Limit |
| --- | --- | --- |
| BIAN Service Landscape | 14.0 is current (February 2026). Its release notes name Consumer Loan and Position Keeping, and rename Payment Initiation to Payment Order Initiation. They add Payment Orchestration, Payment Confirmation, Payment Settlement and Payee Management, and rename Payment Rail Operations to Payment Rail. | They also add Customer Consent and Partner Management. The other 23 names come from the public 10.0 landscape. 14.0's notes do not list them as removed, but 11.0 to 13.0 were not checked, and the 14.0 portal needs registration. The notes do not define the payment domains, so their descriptions here are this model's reading. Each service domain carries a `BIAN evidence` property. |
| OSFI E-23, E-21, B-13 | E-23 takes effect on 1 May 2027 and covers AI and machine learning. Full adherence to E-21 was expected by 1 September 2026. B-13 has applied since 1 January 2024. | B-13 was first read in a law firm summary. Its sections on architecture (2.1), risk indicators (1.2.1) and regular improvement (1.3.1) were then read on the [OSFI site](https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/technology-cyber-risk-management). |
| Criminal rate of interest | 35% APR since 1 January 2025. | Exemptions for some commercial, pawn and payday loans are not modelled. |
| Consumer protection (SOR/2021-181) | Information box, APR and disclosure statement for fixed-rate loans. | Section numbers are not cited in the model. |
| PCMLTFA identity rules | Verify account holders before the first transaction other than an initial deposit. | Exceptions are not modelled. |
| Quebec Law 25, section 12.1 | Notice, explanation and human review for fully automated decisions. | Read in a secondary source. |
| Consumer-driven banking | The Act received royal assent on 26 March 2026. The regulations proposed in June 2026 cover consent renewal every 12 months, five-year records, 99.5% availability and a registry check. The first phase is read-only. | No final regulations were found, so they are modelled as a rule to watch. |
| FAPI 2.0 | Chosen by the Bank of Canada on 11 December 2026. The profile requires access tokens tied to the client. | Bank of Canada guidance has not been published yet. |
| OSFI incident reporting advisory | Incidents are reported within 24 hours, or sooner if possible. | OSFI's separate testing framework (I-CRT) applies to systemically important banks, so it is not modelled. |
| Post-quantum cryptography | OSFI's December 2026 letter asks institutions to speed up migration and to use solutions that can be replaced quickly. | It sets no dates. |
| Critical Cyber Systems Protection Act | Assented to in June 2026 and not in force. Incident reports would be due within 72 hours at most. | A law firm summary lists banking systems under OSFI. The schedule itself was not read. |
| OSFI B-10, third-party risk | Covers audit access, record location, incident notice, concentration and exit plans for critical vendors. In effect since 1 May 2024. | The date comes from a law firm summary. |
| SAP | Mainstream maintenance for SAP ERP 6.0 ends in 2027, with optional extended maintenance to 2030. S/4HANA Cloud Private Edition keeps more room for extensions than the public edition. | The product page for the private edition could not be opened. |
| Workday | SAP publishes ready-made flows with Workday: workers go to S/4HANA, cost centers go to Workday. Workday offers payroll for Canada. | The flow guide dates from 2021. No statement on where Canadian data is hosted was found, so the HR contract marks it as to confirm. |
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
