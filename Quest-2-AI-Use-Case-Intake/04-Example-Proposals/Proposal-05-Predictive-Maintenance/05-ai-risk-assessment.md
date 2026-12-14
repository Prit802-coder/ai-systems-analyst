# AI Predictive Maintenance System - AI Risk Assessment

**Proposal ID:** P05

## 1. Risk Method
Likelihood and impact use the framework's 1-5 scales. Initial and residual risk scores are calculated as likelihood x impact:

- Low: 1-4
- Moderate: 5-9
- High: 10-16
- Critical: 17-25

Residual ratings are illustrative planning estimates and require safety, operational, data, and OT-security validation.

## 2. Initial Risk Register
| Risk ID | Risk | Category | Initial likelihood | Initial impact | Initial score | Initial level | Risk owner |
|---|---|---|---:|---:|---:|---|---|
| R-01 | Missed equipment failure or unsafe maintenance timing | Safety and reliability | 3 | 5 | 15 | High | Operations Safety Lead |
| R-02 | False alerts generate unnecessary shutdowns or missed work | Operational | 4 | 4 | 16 | High | Maintenance Manager |
| R-03 | Sensor drift or incomplete operational data | Data quality | 4 | 4 | 16 | High | Asset Data Owner |
| R-04 | Cyber compromise or unsafe control-system integration | Cybersecurity | 3 | 5 | 15 | High | OT Security Team |

## 3. Mitigation, Residual Risk, and Verification
| Risk ID | Proposed mitigation actions | Residual likelihood | Residual impact | Residual score | Residual level | Risk owner | Verification status | Required evidence |
|---|---|---:|---:|---:|---|---|---|---|
| R-01 | Complete hazard analysis; validate predictions in shadow mode; use conservative thresholds; preserve physical inspections and safe shutdown procedures. | 2 | 5 | 10 | High | Operations Safety Lead | Pending verification | Safety hazard analysis, validation report, shadow-test results, shutdown procedure |
| R-02 | Compare against an operational baseline; use precision monitoring and threshold review; require maintenance-human confirmation before action. | 3 | 4 | 12 | High | Maintenance Manager | Pending verification | Baseline comparison, false-alert report, review SOP, human-confirmation evidence |
| R-03 | Calibrate sensors; detect missing or drifting data; define missing-data treatment; validate maintenance labels and monitoring coverage. | 3 | 4 | 12 | High | Asset Data Owner | Pending verification | Sensor calibration record, data-quality report, drift dashboard, coverage analysis |
| R-04 | Segregate operational networks; apply least privilege; control and sign changes; monitor interfaces; maintain incident and recovery procedures. | 2 | 5 | 10 | High | OT Security Team | Pending verification | OT security review, network test, access review, recovery and incident-response exercise |

## 4. Residual-Risk Acceptance
Residual risk may be accepted only by the authorized operational and safety risk owners after independent validation and implementation of the approved controls. No operational recommendation is authorized while critical conditions remain open.

**Illustrative Risk Management Readiness Score:** 62/100

This score reflects substantial evidence gaps and does not reduce the severe potential impact of safety and OT failures.
