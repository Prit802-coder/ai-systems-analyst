# AI Customer Support Chatbot - AI Risk Assessment

**Proposal ID:** P01

## 1. Risk Method
Likelihood and impact use the framework's 1-5 scales. Initial and residual risk scores are calculated as likelihood x impact:

- Low: 1-4
- Moderate: 5-9
- High: 10-16
- Critical: 17-25

All residual ratings are illustrative estimates of the risk remaining after proposed controls. They are not verified residual-risk conclusions.

## 2. Initial Risk Register
| Risk ID | Risk | Category | Initial likelihood | Initial impact | Initial score | Initial level | Risk owner |
|---|---|---|---:|---:|---:|---|---|
| R-01 | Hallucinated or unsupported customer advice | Accuracy and reliability | 4 | 5 | 20 | Critical | AI and Customer Support Leads |
| R-02 | Disclosure of customer or confidential information | Privacy and security | 3 | 5 | 15 | High | Privacy and Security Teams |
| R-03 | Incorrect or inconsistent answer after approved content changes | Operational and accuracy | 3 | 4 | 12 | High | Knowledge Manager |
| R-04 | Over-reliance on the chatbot during escalations | Human oversight | 3 | 4 | 12 | High | Customer Support Lead |

## 3. Mitigation, Residual Risk, and Verification
| Risk ID | Proposed mitigation actions | Residual likelihood | Residual impact | Residual score | Residual level | Risk owner | Verification status | Required evidence |
|---|---|---:|---:|---:|---|---|---|---|
| R-01 | Ground answers in approved sources; include citations; use confidence thresholds; block unsupported claims; require human handoff for high-risk requests. | 3 | 4 | 12 | High | AI and Customer Support Leads | Pending implementation evidence | Approved-content benchmark, hallucination test report, citation sampling, escalation logs |
| R-02 | Apply data minimization and masking; role-based access; encryption; secure vendor terms; restrict sensitive data from prompts and logs. | 2 | 4 | 8 | Moderate | Privacy and Security Teams | Pending implementation evidence | Privacy review, data-flow record, access-control test, vendor DPA and security review |
| R-03 | Use versioned knowledge; monitor drift; run regression tests; review failed answers; establish rapid content-withdrawal procedures. | 2 | 3 | 6 | Moderate | Knowledge Manager | Pending implementation evidence | Regression results, knowledge-version record, monitoring dashboard, incident sample |
| R-04 | Preserve agent authority; provide clear system limitations; set escalation service levels; provide a customer challenge route. | 2 | 3 | 6 | Moderate | Customer Support Lead | Pending implementation evidence | Human-handoff test, SOP, escalation SLA, user challenge procedure |

## 4. Residual-Risk Acceptance
The residual scores are only planning estimates. No residual risk may be accepted until controls are implemented, tested, and verified by the identified owner and relevant governance authority.

**Illustrative Risk Management Readiness Score:** 72/100

This score measures management readiness, not the severity of the identified risks.
