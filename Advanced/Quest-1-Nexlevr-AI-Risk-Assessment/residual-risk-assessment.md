## 1. Introduction

Residual Risk Assessment is an important stage of the AI risk management process.

In the previous steps:

- Step 4 identified 25 potential AI-related risks.
- Step 5 assessed the inherent risk levels using a 5 × 5 risk matrix.
- Step 6 documented the risks in a professional AI Risk Register.
- Step 7 developed 25 proposed mitigation controls to reduce the identified risks.

The objective of this step is to estimate the level of risk that may remain after the proposed mitigation controls have been successfully implemented.

Even after implementing security controls, an organization cannot always eliminate every risk completely. Some level of risk may remain because of technical limitations, human errors, unexpected situations, or evolving security threats.

This remaining risk is known as **Residual Risk**.

**Scenario:** Fictional Nexlevr AI customer support deployment.

**Assessment Status:** Preliminary target residual risk assessment. Proposed controls have not yet been implemented or tested.

---

## 2. Understanding Inherent Risk and Residual Risk

Before calculating residual risks, it is important to understand the difference between inherent and residual risk.

### 2.1 Inherent Risk

Inherent risk is the level of risk that exists before considering the effect of additional mitigation controls.

For example:

An AI customer support assistant may be vulnerable to prompt injection attacks.

An attacker could manipulate the AI assistant through malicious instructions and potentially cause unauthorized information disclosure.

Before applying additional security controls, this risk may have:

- Likelihood = 4
- Impact = 5

Inherent Risk Score = 4 × 5 = 20 (Critical).

### 2.2 Residual Risk

Residual risk is the level of risk that remains after mitigation controls have been implemented and are operating effectively.

For the same prompt injection risk, assume the organization successfully implements:

- Prompt injection detection and testing.
- Separation of trusted instructions from untrusted content.
- Least-privilege tool permissions.
- Human approval for sensitive actions.
- Security monitoring.

These controls may reduce the likelihood of a successful attack.

For planning purposes, the estimated likelihood could decrease from 4 to 2.

The impact remains 5 because a successful attack could still have serious consequences.

Target Residual Risk Score = 2 × 5 = 10 (High).

This demonstrates that mitigation controls can reduce risk without necessarily eliminating it.

**Important:** The example is an illustrative estimate. The actual residual risk can only be established after the controls have been implemented, tested, and supported by evidence.

---

## 3. Residual Risk Assessment Methodology

We will use the same 5 × 5 qualitative risk assessment methodology established in Step 5.

This maintains consistency across the project.

### 3.1 Risk Score Calculation

The formula remains unchanged:

**Risk Score = Likelihood × Impact**

Both likelihood and impact will be evaluated using scores from 1 to 5.

### 3.2 Likelihood Scale

| Score | Rating | Description |
|---|---|---|
| 1 | Rare | Very unlikely to occur. |
| 2 | Unlikely | Could occur, but is not expected. |
| 3 | Possible | May occur occasionally. |
| 4 | Likely | Expected to occur in some circumstances. |
| 5 | Almost Certain | Expected to occur frequently. |

### 3.3 Impact Scale

| Score | Rating | Description |
|---|---|---|
| 1 | Insignificant | Negligible consequences. |
| 2 | Minor | Small disruption that can be easily recovered from. |
| 3 | Moderate | Noticeable operational or business impact. |
| 4 | Major | Significant financial, privacy, or operational damage. |
| 5 | Severe | Major legal, security, safety, or reputational consequences. |

### 3.4 Risk Classification

We will continue using the classification thresholds established in Step 5.

| Risk Score | Risk Level | Required Action |
|---|---|---|
| 1–4 | Low | Routine monitoring. |
| 5–9 | Medium | Planned mitigation and monitoring. |
| 10–16 | High | Priority mitigation and management attention. |
| 17–25 | Critical | Immediate attention and mitigation planning. |

---

## 4. Relationship Between Mitigation Controls and Residual Risk

Each residual risk estimate must be connected to the mitigation controls developed in Step 7.

The following table explains how the proposed controls are expected to reduce the likelihood of different risks.

| Risk ID | Risk Name | Related Control | Expected Risk Reduction |
|---|---|---|---|
| R01 | AI Hallucination | CTL-001 | Grounded responses and validation may reduce incorrect AI outputs. |
| R02 | Inaccurate Knowledge Retrieval | CTL-002 | Knowledge-base quality management may reduce inaccurate retrieval. |
| R03 | Context Misinterpretation | CTL-003 | Context validation and clarification may reduce misunderstandings. |
| R04 | Inconsistent Responses | CTL-004 | Consistency and regression testing may reduce response variations. |
| R05 | Sensitive Data Leakage | CTL-005 | DLP and output filtering may reduce unauthorized data disclosure. |
| R06 | Personal Data Exposure | CTL-006 | Privacy controls and restricted access may reduce exposure. |
| R07 | Excessive Data Retention | CTL-007 | Retention policies and automated deletion may reduce unnecessary storage. |
| R08 | Third-Party Data Exposure | CTL-008 | Vendor assessments and data-sharing restrictions may reduce third-party exposure. |
| R09 | Prompt Injection | CTL-009 | Layered prompt security and restricted tool permissions may reduce successful attacks. |
| R10 | Unauthorized Access | CTL-010 | MFA and RBAC may reduce unauthorized access. |
| R11 | API Security Vulnerability | CTL-011 | Secure API management may reduce exploitation opportunities. |
| R12 | Account Compromise | CTL-012 | Account security and suspicious-login detection may reduce account takeover. |
| R13 | Malicious Document Injection | CTL-013 | Document validation and secure ingestion may reduce malicious document threats. |
| R14 | System Downtime | CTL-014 | Monitoring and disaster recovery may reduce service disruption. |
| R15 | Third-Party Service Failure | CTL-015 | Service monitoring and fallback mechanisms may reduce dependency-related disruption. |
| R16 | Performance Degradation | CTL-016 | Performance monitoring and load testing may reduce performance problems. |
| R17 | Integration Failure | CTL-017 | Integration testing and error handling may reduce integration failures. |
| R18 | Lack of Human Oversight | CTL-018 | Human approval and escalation workflows may reduce unsupervised high-impact actions. |
| R19 | Unclear Accountability | CTL-019 | Defined ownership and governance responsibilities may reduce accountability gaps. |
| R20 | Inadequate Audit Logging | CTL-020 | Centralized logging and monitoring may reduce gaps in incident detection and investigation. |
| R21 | Algorithmic Bias | CTL-021 | Fairness evaluation may reduce undetected biased behavior. |
| R22 | Over-Reliance on AI | CTL-022 | Responsible AI guidance and human support may reduce excessive reliance. |
| R23 | Lack of Transparency | CTL-023 | AI disclosure and clear communication may reduce customer confusion. |
| R24 | Regulatory Non-Compliance | CTL-024 | Compliance assessments may reduce the likelihood of regulatory gaps. |
| R25 | Intellectual Property Violation | CTL-025 | Licensing reviews and content controls may reduce potential IP violations. |

---

## 5. Target Residual Risk Assessment of All 25 Risks

The following table provides preliminary target residual risk estimates for the Nexlevr AI customer support deployment.

These estimates assume that the proposed mitigation controls are successfully implemented, operate as intended, and pass their defined effectiveness tests.

The likelihood score is reduced where the proposed controls are expected to reduce the probability of an incident.

The impact score is not automatically reduced because the consequences of a successful incident may remain serious even after controls are implemented.

| Risk ID | Risk Name | Target Likelihood | Target Impact | Target Residual Score | Target Residual Level |
|---|---|---:|---:|---:|---|
| R01 | AI Hallucination | 2 | 4 | 8 | Medium |
| R02 | Inaccurate Knowledge Retrieval | 2 | 3 | 6 | Medium |
| R03 | Context Misinterpretation | 2 | 3 | 6 | Medium |
| R04 | Inconsistent Responses | 2 | 2 | 4 | Low |
| R05 | Sensitive Data Leakage | 2 | 5 | 10 | High |
| R06 | Personal Data Exposure | 2 | 5 | 10 | High |
| R07 | Excessive Data Retention | 1 | 4 | 4 | Low |
| R08 | Third-Party Data Exposure | 2 | 5 | 10 | High |
| R09 | Prompt Injection | 2 | 5 | 10 | High |
| R10 | Unauthorized Access | 2 | 5 | 10 | High |
| R11 | API Security Vulnerability | 2 | 4 | 8 | Medium |
| R12 | Account Compromise | 2 | 5 | 10 | High |
| R13 | Malicious Document Injection | 2 | 4 | 8 | Medium |
| R14 | System Downtime | 2 | 4 | 8 | Medium |
| R15 | Third-Party Service Failure | 2 | 4 | 8 | Medium |
| R16 | Performance Degradation | 2 | 3 | 6 | Medium |
| R17 | Integration Failure | 2 | 3 | 6 | Medium |
| R18 | Lack of Human Oversight | 2 | 5 | 10 | High |
| R19 | Unclear Accountability | 1 | 4 | 4 | Low |
| R20 | Inadequate Audit Logging | 2 | 4 | 8 | Medium |
| R21 | Algorithmic Bias | 2 | 4 | 8 | Medium |
| R22 | Over-Reliance on AI | 2 | 4 | 8 | Medium |
| R23 | Lack of Transparency | 2 | 3 | 6 | Medium |
| R24 | Regulatory Non-Compliance | 1 | 5 | 5 | Medium |
| R25 | Intellectual Property Violation | 1 | 4 | 4 | Low |

**Important:** These are analyst-defined target estimates for planning purposes. They are not measured residual risk scores or evidence that the controls are effective.

---

## 6. Comparison of Inherent Risk and Target Residual Risk

This section compares the original inherent risk scores with the estimated target residual risk scores.

It helps us understand the expected reduction in risk after successful implementation of the proposed controls.

| Risk ID | Risk Name | Inherent Score | Target Residual Score | Expected Reduction |
|---|---|---:|---:|---:|
| R01 | AI Hallucination | 16 | 8 | 8 |
| R02 | Inaccurate Knowledge Retrieval | 12 | 6 | 6 |
| R03 | Context Misinterpretation | 12 | 6 | 6 |
| R04 | Inconsistent Responses | 9 | 4 | 5 |
| R05 | Sensitive Data Leakage | 15 | 10 | 5 |
| R06 | Personal Data Exposure | 15 | 10 | 5 |
| R07 | Excessive Data Retention | 12 | 4 | 8 |
| R08 | Third-Party Data Exposure | 15 | 10 | 5 |
| R09 | Prompt Injection | 20 | 10 | 10 |
| R10 | Unauthorized Access | 15 | 10 | 5 |
| R11 | API Security Vulnerability | 12 | 8 | 4 |
| R12 | Account Compromise | 15 | 10 | 5 |
| R13 | Malicious Document Injection | 12 | 8 | 4 |
| R14 | System Downtime | 12 | 8 | 4 |
| R15 | Third-Party Service Failure | 12 | 8 | 4 |
| R16 | Performance Degradation | 9 | 6 | 3 |
| R17 | Integration Failure | 12 | 6 | 6 |
| R18 | Lack of Human Oversight | 15 | 10 | 5 |
| R19 | Unclear Accountability | 8 | 4 | 4 |
| R20 | Inadequate Audit Logging | 12 | 8 | 4 |
| R21 | Algorithmic Bias | 12 | 8 | 4 |
| R22 | Over-Reliance on AI | 16 | 8 | 8 |
| R23 | Lack of Transparency | 9 | 6 | 3 |
| R24 | Regulatory Non-Compliance | 10 | 5 | 5 |
| R25 | Intellectual Property Violation | 8 | 4 | 4 |

### 6.1 Understanding the Reduction

The comparison indicates that the proposed controls are expected to reduce the likelihood of several identified risks.

For example:

**R09 – Prompt Injection**

- Inherent Risk Score = 20 (Critical).
- Target Residual Risk Score = 10 (High).
- Expected Score Reduction = 10 points.

This reduction is based on the expected contribution of layered prompt security, restricted tool permissions, adversarial testing, and human approval.

However, the impact remains Severe because a successful prompt injection attack could still have serious consequences.

Therefore, this risk remains High even after the estimated reduction.

### 6.2 Important Interpretation

A reduction in risk score does not mean that a risk has been completely eliminated.

Some risks continue to have severe potential consequences.

For example, data exposure, account compromise, and prompt injection may still cause substantial damage if preventive controls fail.

Such risks require continuous monitoring and additional security measures.

---

## 7. Target Residual Risk Distribution

After estimating the target residual risk scores for all 25 risks, the following distribution is obtained.

| Target Risk Level | Number of Risks | Percentage |
|---|---:|---:|
| Critical | 0 | 0% |
| High | 7 | 28% |
| Medium | 15 | 60% |
| Low | 3 | 12% |
| **Total** | **25** | **100%** |

### 7.1 Distribution Analysis

The preliminary target assessment indicates:

- No risks are estimated to remain Critical.
- Seven risks are estimated to remain High.
- Fifteen risks are estimated to remain Medium.
- Three risks are estimated to become Low.

This represents an expected improvement compared with the inherent risk assessment.

However, seven risks remain High because their potential consequences are still severe.

These risks require continued mitigation, management attention, and formal review.

**Note:** This is a forecast based on assumed successful control implementation. The actual distribution may be different after testing and validation.

---

## 8. Risks Requiring Further Attention

Even after the proposed mitigation controls are assumed to be effective, certain risks retain High target residual ratings.

These risks require additional attention before the system can be considered ready for production deployment.

| Risk ID | Risk Name | Target Residual Score | Further Attention Required |
|---|---|---:|---|
| R05 | Sensitive Data Leakage | 10 – High | Validate DLP, output filtering, and access restrictions through security testing. |
| R06 | Personal Data Exposure | 10 – High | Verify privacy safeguards, encryption, and access permissions. |
| R08 | Third-Party Data Exposure | 10 – High | Review vendor security evidence and contractual data protection requirements. |
| R09 | Prompt Injection | 10 – High | Conduct adversarial testing and verify that unauthorized tool actions are blocked. |
| R10 | Unauthorized Access | 10 – High | Test MFA, RBAC, privileged access, and authentication monitoring. |
| R12 | Account Compromise | 10 – High | Validate account takeover detection and recovery procedures. |
| R18 | Lack of Human Oversight | 10 – High | Test escalation workflows and human approval for high-impact actions. |

### Recommended Actions

1. Conduct security testing of critical controls.
2. Verify that sensitive information cannot be accessed without authorization.
3. Perform prompt injection and adversarial testing.
4. Test human escalation and approval workflows.
5. Review third-party security and privacy arrangements.
6. Assign responsible owners to remaining High risks.
7. Obtain appropriate management approval before accepting any remaining High risks.

A High residual risk should not automatically be accepted simply because mitigation controls exist.

---

## 9. Current Residual Risk Status

It is important to distinguish the estimated target residual risk from the actual current risk status.

At this stage:

- The 25 mitigation controls are proposed.
- Their implementation has not been confirmed.
- Their effectiveness has not been tested.
- No supporting implementation evidence has been collected.

Therefore, the actual residual risk levels cannot yet be confirmed.

The following table describes the assessment status.

| Assessment Element | Current Status |
|---|---|
| Inherent Risk Assessment | Completed – Preliminary |
| Risk Register | Completed – Proposed |
| Mitigation Control Design | Completed – Proposed |
| Control Implementation | Not Started / Not Verified |
| Control Effectiveness Testing | Not Started |
| Actual Residual Risk Assessment | Pending |
| Target Residual Risk Estimates | Completed – Preliminary |
| Residual Risk Acceptance | Pending Management Review |

**Important:** The target residual scores in this document must not be presented as verified current risk scores. Once the controls are implemented and tested, the organization should reassess likelihood and impact using actual evidence.

---

## 10. Residual Risk Monitoring and Review

Residual risks should be reviewed regularly to ensure that the implemented controls continue to operate effectively.

The following monitoring activities are recommended:

| Monitoring Activity | Purpose | Suggested Frequency |
|---|---|---|
| AI Response Evaluation | Identify inaccurate or misleading AI responses. | Monthly |
| Prompt Injection Testing | Evaluate resistance to malicious instructions. | Quarterly and after significant changes |
| Access Control Review | Verify authorized access and permissions. | Quarterly |
| Privacy Assessment | Review personal data handling and protection. | Quarterly |
| API Security Testing | Identify potential API vulnerabilities. | Quarterly and after significant changes |
| Vendor Security Review | Evaluate third-party security and privacy risks. | Annually and after major vendor changes |
| Backup and Recovery Testing | Verify system restoration capabilities. | Quarterly |
| Human Escalation Review | Evaluate whether sensitive queries receive human attention. | Monthly |
| Compliance Review | Identify changes in applicable requirements. | Periodically and when regulations change |
| Risk Register Review | Reassess risk ratings and mitigation progress. | Quarterly |

These are proposed review intervals for the exercise. Actual frequencies should be approved according to business requirements, threat exposure, legal obligations, and organizational risk policies.

---

## 11. Assumptions and Limitations

The following assumptions apply to this residual risk assessment:

1. The Nexlevr AI customer support deployment is a fictional scenario.
2. Inherent risk scores are taken from Step 5.
3. Proposed mitigation controls are taken from Step 7.
4. Target residual scores represent preliminary analyst estimates.
5. The estimates assume that proposed controls are successfully implemented and operate effectively.
6. No control has been independently verified or tested.
7. Actual residual risk scores may differ from the target estimates.
8. The impact score is retained where mitigation is expected to reduce the likelihood without eliminating the potential severity of an incident.
9. Management approval is required before accepting significant remaining risks.
10. Risk ratings should be reassessed whenever major changes occur in the AI system, its integrations, data sources, or operating environment.

---

## 12. Conclusion

The Residual Risk Assessment establishes a preliminary understanding of the risks expected to remain after implementing the proposed mitigation controls.

All 25 identified risks have been evaluated using the same 5 × 5 likelihood and impact methodology established in Step 5.

The target assessment indicates:

- 0 Critical risks.
- 7 High risks.
- 15 Medium risks.
- 3 Low risks.

Prompt Injection, Sensitive Data Leakage, Personal Data Exposure, Third-Party Data Exposure, Unauthorized Access, Account Compromise, and Lack of Human Oversight remain the most significant target residual risks.

These risks require continued attention even after the proposed controls are implemented.

Most importantly, the estimated reductions must be validated through actual implementation, testing, and monitoring.

The results of this step provide a foundation for deciding whether the remaining risks are acceptable, require additional treatment, or need management approval.
