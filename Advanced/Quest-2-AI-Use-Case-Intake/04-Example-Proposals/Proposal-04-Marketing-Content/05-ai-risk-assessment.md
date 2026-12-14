# AI Marketing Content Generator - AI Risk Assessment

**Proposal ID:** P04

## 1. Risk Method
Likelihood and impact use the framework's 1-5 scales. Initial and residual risk scores are calculated as likelihood x impact:

- Low: 1-4
- Moderate: 5-9
- High: 10-16
- Critical: 17-25

Residual ratings are illustrative planning estimates and remain unverified until quality, legal, security, and brand controls are tested.

## 2. Initial Risk Register
| Risk ID | Risk | Category | Initial likelihood | Initial impact | Initial score | Initial level | Risk owner |
|---|---|---|---:|---:|---:|---|---|
| R-01 | Copyright or licensing violation | Intellectual property and legal | 3 | 5 | 15 | High | Brand Legal Lead |
| R-02 | Misinformation or unsupported claims | Accuracy and public communication | 4 | 4 | 16 | High | Marketing Compliance Lead |
| R-03 | Brand or reputational harm | Reputation | 3 | 5 | 15 | High | Brand Director |
| R-04 | Leakage of confidential campaign information | Privacy and security | 3 | 4 | 12 | High | Security and Marketing Leads |

## 3. Mitigation, Residual Risk, and Verification
| Risk ID | Proposed mitigation actions | Residual likelihood | Residual impact | Residual score | Residual level | Risk owner | Verification status | Required evidence |
|---|---|---:|---:|---:|---|---|---|---|
| R-01 | Restrict approved sources; run output and trademark checks; confirm model, text, image, font and commercial-use terms; escalate unclear rights. | 2 | 5 | 10 | High | Brand Legal Lead | Pending verification | License review, vendor terms, source inventory, output-rights review |
| R-02 | Require source grounding and fact-checking; block unsupported claims; obtain qualified human approval before publication. | 3 | 4 | 12 | High | Marketing Compliance Lead | Pending verification | Claim test set, approval log, fact-check SOP, red-team report |
| R-03 | Apply brand and tone guides; conduct prepublication red-team testing; maintain rollback and incident procedures. | 2 | 5 | 10 | High | Brand Director | Pending verification | Brand review record, red-team results, rollback and incident test |
| R-04 | Use approved accounts and prompts; exclude confidential and personal data; apply access controls and vendor configuration controls. | 2 | 4 | 8 | Moderate | Security and Marketing Leads | Pending verification | Prompt-data review, access-control test, vendor configuration record |

## 4. Residual-Risk Acceptance
Residual risk must be re-evaluated after legal, claim-review, brand, and security controls are implemented and verified. External publishing is not authorized until applicable conditions are complete.

**Illustrative Risk Management Readiness Score:** 70/100

This score indicates planned management arrangements, not verified control effectiveness.
