# AI Financial Fraud Detection System - AI Risk Assessment

**Proposal ID:** P03

## 1. Risk Method
Likelihood and impact use the framework's 1-5 scales. Initial and residual risk scores are calculated as likelihood x impact:

- Low: 1-4
- Moderate: 5-9
- High: 10-16
- Critical: 17-25

Residual ratings are illustrative planning estimates and must be validated through model, security, and operational testing.

## 2. Initial Risk Register
| Risk ID | Risk | Category | Initial likelihood | Initial impact | Initial score | Initial level | Risk owner |
|---|---|---|---:|---:|---:|---|---|
| R-01 | Fraud detection misses or false negatives | Accuracy and reliability | 4 | 5 | 20 | Critical | Fraud Operations Lead |
| R-02 | False positives interrupt legitimate customers | Customer impact | 4 | 4 | 16 | High | Fraud Operations Lead |
| R-03 | Poisoned or compromised transaction data | Cybersecurity | 3 | 5 | 15 | High | Security Team |
| R-04 | Over-reliance on model alerts | Human oversight | 3 | 4 | 12 | High | Fraud Investigation Manager |

## 3. Mitigation, Residual Risk, and Verification
| Risk ID | Proposed mitigation actions | Residual likelihood | Residual impact | Residual score | Residual level | Risk owner | Verification status | Required evidence |
|---|---|---:|---:|---:|---|---|---|---|
| R-01 | Calibrate thresholds; monitor recall and precision; use layered controls; review missed-fraud incidents; establish rapid escalation and rollback. | 3 | 5 | 15 | High | Fraud Operations Lead | Pending verification | Independent back-test, calibration report, recall/precision by segment, incident procedure |
| R-02 | Use human escalation and appeal; test customer segments; tune thresholds; prevent unsupported automatic customer penalties. | 3 | 3 | 9 | Moderate | Fraud Operations Lead | Pending verification | False-positive test report, customer escalation log, appeal procedure, audit trail |
| R-03 | Apply data integrity controls, feature monitoring, least privilege, encryption, audit logs, data-source integrity checks, and incident response. | 2 | 5 | 10 | High | Security Team | Pending verification | Security test, access review, integrity monitoring, incident-response exercise |
| R-04 | Require analyst evidence and judgment, review override reasons, monitor alert quality, and revalidate model performance. | 2 | 4 | 8 | Moderate | Fraud Investigation Manager | Pending verification | Investigative SOP, override audit, periodic quality review |

## 4. Residual-Risk Acceptance
Residual risk cannot be accepted by the proposal owner alone. The AI Governance Committee and relevant model-risk, security, privacy, and operations authorities must verify controls and accept only residual risks within delegated authority.

**Illustrative Risk Management Readiness Score:** 65/100

This score reflects pending model and specialist validation rather than low inherent risk.
