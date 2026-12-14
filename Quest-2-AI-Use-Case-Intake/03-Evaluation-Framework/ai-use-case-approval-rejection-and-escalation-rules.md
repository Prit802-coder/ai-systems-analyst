# AI Use-Case Approval, Rejection and Escalation Decision Rules

## 1. Introduction

This document defines the decision rules used to determine whether a proposed AI use case should be approved, conditionally approved, rejected, or deferred for further assessment.

The purpose is to ensure that AI proposals are evaluated consistently, transparently, and responsibly.

These rules use the evaluation criteria, assessment frameworks, risk assessment methodology, and overall scoring methodology developed for this project.

The decision framework is a proposed governance baseline. Each organization must adapt it to its own policies, applicable laws, risk appetite, and approval authorities.

## 2. Objectives

The objectives of this framework are to:

- Establish clear approval and rejection conditions.
- Ensure that high-scoring proposals do not bypass mandatory requirements.
- Identify proposals requiring additional specialist review.
- Define when conditional approval is appropriate.
- Establish escalation procedures for serious or unresolved concerns.
- Maintain documented and accountable decision-making.

## 3. Available Decision Outcomes

Every evaluated AI proposal must receive one of the following outcomes.

### 3.1 Approved

A proposal may be approved when:

- The required assessments are completed.
- The proposal demonstrates sufficient business value.
- Technical feasibility has been established.
- Data and privacy requirements are adequately addressed.
- Risks are within the organization's accepted risk appetite.
- Applicable legal and regulatory requirements are satisfied.
- Required human oversight and accountability arrangements are established.
- All mandatory approvals have been obtained.

Approval allows the proposal to proceed to the next authorized project stage. It does not automatically authorize unrestricted production deployment.

### 3.2 Conditionally Approved

A proposal may receive conditional approval when:

- Its overall evaluation is acceptable.
- No mandatory legal, safety, privacy, or security requirement is being bypassed.
- Remaining issues are limited, understood, and manageable.
- Specific corrective actions can be completed before the relevant project milestone.
- Responsible owners and deadlines are assigned.
- Appropriate verification is planned.

Each condition must have:

- A clearly described issue.
- A required corrective action.
- An assigned responsible person or team.
- A target completion date.
- Evidence required to demonstrate completion.
- A verification or sign-off authority.

A proposal must not enter a restricted activity or production stage until its applicable conditions have been satisfied and verified.

### 3.3 Rejected

A proposal should be rejected when:

- Its intended purpose or functionality is unlawful or prohibited.
- It presents unacceptable risks that cannot reasonably be mitigated.
- It lacks a legitimate and sufficiently justified business purpose.
- Required data cannot legally or ethically be obtained or used.
- Critical safety, privacy, security, or fairness concerns remain unresolved.
- The proposed solution is fundamentally infeasible.
- The proposal cannot meet mandatory organizational requirements.

A rejection decision must include documented reasons.

A rejected proposal may be redesigned and resubmitted if the underlying concerns can be addressed.

### 3.4 Deferred for Further Assessment

A proposal should be deferred when:

- Important information is missing.
- Required evidence has not been provided.
- Specialist assessments are incomplete.
- Applicable legal requirements need clarification.
- Technical feasibility has not been demonstrated.
- Risk levels cannot yet be reliably determined.
- Stakeholders have unresolved concerns requiring investigation.

A deferred proposal must identify the missing information, responsible person or team, and expected next review date.

Deferral is not equivalent to approval or rejection.

## 4. Overall Score-Based Decision Guidance

The following score ranges provide initial decision guidance.

| Overall Score | Classification | Initial Decision Guidance |
|---|---|---|
| 85–100 | Excellent | Eligible for approval consideration |
| 70–84 | Good | Eligible for approval or conditional approval consideration |
| 50–69 | Moderate | Usually requires improvement and further review |
| 30–49 | Low | Generally unsuitable without significant redesign |
| 0–29 | Very Low | Generally recommended for rejection |

Important:

- These ranges are decision guidance, not automatic approval rules.
- A high score does not guarantee approval.
- Mandatory requirements and unresolved critical risks take priority.
- A proposal with incomplete mandatory assessments must not receive a final approval decision.
- The governance authority must document the reasoning behind the final outcome.

## 5. Mandatory Decision Gates

Before approving any AI proposal, reviewers must examine the following mandatory gates.

### Gate 1: Legal and Regulatory Requirements

Check whether:

- The proposed use is legally permitted.
- Applicable regulatory obligations have been identified.
- Required legal reviews and approvals are completed.
- Data usage and processing have a valid legal basis where required.

Failure to satisfy a mandatory legal requirement prevents approval.

### Gate 2: Data Protection and Privacy

Check whether:

- The organization has appropriate authority to use the data.
- Personal and sensitive information is appropriately protected.
- Data collection and processing are justified.
- Required privacy safeguards are established.
- Data retention and deletion requirements are addressed.

Unresolved critical privacy violations prevent approval.

### Gate 3: Safety and Responsible AI

Check whether:

- Potential harm to individuals or society has been assessed.
- Bias and discrimination risks have been examined.
- Human oversight is appropriate for the use case.
- Safety controls and escalation mechanisms are established.

Unacceptable and unmitigated safety risks prevent approval.

### Gate 4: Cybersecurity

Check whether:

- Security threats have been assessed.
- Access controls are defined.
- Sensitive information is protected.
- Critical vulnerabilities are addressed.
- Security testing and monitoring are planned.

Unresolved critical security vulnerabilities prevent approval.

### Gate 5: Accountability and Governance

Check whether:

- A business owner is assigned.
- Technical ownership is established.
- Responsibilities are documented.
- Required specialist reviews are completed.
- Monitoring and incident management responsibilities are defined.

Missing mandatory governance arrangements must be resolved before approval.

## 6. Escalation Rules

Escalation is required when a proposal involves concerns that cannot be resolved through routine assessment.

### 6.1 High-Risk Proposals

Proposals involving high or critical risks must be escalated to the appropriate governance authority.

Examples include:

- AI systems influencing employment decisions.
- AI systems affecting financial eligibility.
- AI systems processing highly sensitive personal information.
- AI systems influencing safety-critical operations.
- AI systems making decisions that could significantly affect individuals.

### 6.2 Legal or Regulatory Uncertainty

Escalate when:

- Applicable laws are unclear.
- Regulatory classification is uncertain.
- Data usage rights are disputed.
- Contractual or licensing obligations are unclear.

The Legal and Compliance team should review the concern before a final decision.

### 6.3 Privacy and Security Concerns

Escalate when:

- Sensitive data may be exposed.
- Data access permissions are unclear.
- Security vulnerabilities remain unresolved.
- The proposal creates significant privacy risks.

The Privacy Officer and Cybersecurity Team should review relevant concerns.

### 6.4 Ethical and Fairness Concerns

Escalate when:

- The system may discriminate against individuals.
- Outcomes may disproportionately affect vulnerable groups.
- Automated decisions lack meaningful human oversight.
- The proposal may create significant social harm.

An appropriate ethics or responsible AI reviewer should assess the issue.

### 6.5 Unresolved Stakeholder Disagreement

Escalate when:

- Reviewers disagree about the proposal's risk level.
- Business and technical teams disagree about feasibility.
- Required approvals cannot be obtained.
- A risk owner and governance authority disagree about accepting residual risk.

The designated governance authority should resolve the disagreement or defer the proposal.

## 7. Conditional Approval Requirements

Conditional approval must never be used to bypass mandatory requirements.

For every condition, reviewers must record:

| Field | Description |
|---|---|
| Condition ID | Unique reference number |
| Identified Issue | Description of the unresolved issue |
| Required Action | Action needed to address the issue |
| Responsible Owner | Person or team responsible |
| Deadline | Target completion date |
| Required Evidence | Proof that the action has been completed |
| Verification Authority | Person or team responsible for checking completion |
| Status | Open, In Progress, Completed, or Overdue |

The proposal must not proceed beyond its approved scope until applicable conditions are verified.

## 8. Decision Authority

The following responsibilities represent a proposed governance arrangement.

| Stakeholder | Decision Responsibility |
|---|---|
| Business Sponsor | Justifies business need and expected value |
| AI Use-Case Owner | Provides proposal information and coordinates actions |
| Technical Lead | Confirms technical feasibility |
| Data Owner | Confirms data availability and authorized use |
| Privacy Officer | Reviews privacy and data protection concerns |
| Cybersecurity Team | Reviews security risks |
| Legal and Compliance Team | Reviews legal and regulatory obligations |
| Ethics Reviewer | Examines fairness and responsible AI concerns |
| AI Governance Committee | Makes or recommends the final governance decision, according to delegated authority |

No individual reviewer should independently override mandatory legal, privacy, safety, or security requirements.

The organization must formally establish who has final approval authority.

## 9. Decision-Making Procedure

The following procedure must be followed for each proposal.

1. Confirm that the intake form is complete.
2. Verify that the proposal is eligible for evaluation.
3. Complete the business value assessment.
4. Complete the technical feasibility assessment.
5. Complete the data readiness and privacy assessment.
6. Complete the risk assessment.
7. Complete the legal and regulatory assessment.
8. Calculate the overall evaluation score.
9. Review all mandatory decision gates.
10. Identify unresolved risks and specialist concerns.
11. Determine whether escalation is required.
12. Select an appropriate decision outcome.
13. Record the decision and supporting evidence.
14. Communicate the outcome to relevant stakeholders.
15. Schedule follow-up reviews where necessary.

## 10. Decision Documentation

Every final decision must be recorded with the following information:

- Proposal ID and title.
- Business sponsor and use-case owner.
- Assessment completion status.
- Overall evaluation score.
- Individual assessment scores.
- Identified risks and residual risks.
- Mandatory gate results.
- Specialist review outcomes.
- Escalation records, if applicable.
- Final decision.
- Decision justification.
- Conditions and corrective actions, if applicable.
- Approving authority.
- Decision date.
- Next review date.

This record provides traceability and supports future audits.

## 11. Decision Examples

### Example A: Strong Proposal

A customer support chatbot receives an overall score of 88/100.

Its data usage is authorized, privacy controls are established, risks are adequately managed, and required reviews are complete.

Suggested outcome: Approved for the next authorized project stage.

### Example B: Good Proposal with Correctable Issues

A predictive maintenance system receives an overall score of 76/100.

Its technical and business assessments are positive, but additional monitoring controls are required.

Suggested outcome: Conditionally approved, provided the required controls are implemented and verified before the relevant operational milestone.

### Example C: High Score with a Critical Concern

An AI recruitment system receives an overall score of 90/100.

However, the assessment identifies unresolved discriminatory outcomes that could unfairly affect candidates.

Suggested outcome: Approval must be withheld. Escalate for specialist review and redesign. Reject if the unacceptable risk cannot be mitigated.

### Example D: Insufficient Evidence

A financial fraud detection proposal has incomplete information about its training data, model performance, and data usage rights.

Suggested outcome: Deferred for further assessment.

### Example E: Fundamentally Unacceptable Proposal

A proposed AI system has an unlawful purpose and cannot be redesigned to satisfy applicable requirements.

Suggested outcome: Rejected with documented justification.

These examples illustrate the decision framework. They are not actual organizational approvals.

## 12. Review and Continuous Improvement

Decision rules should be reviewed periodically to ensure they remain appropriate.

Reviews should consider:

- Changes in applicable laws and regulations.
- New AI technologies and threats.
- Lessons from incidents and audits.
- Changes in organizational risk appetite.
- Feedback from business and technical stakeholders.
- Effectiveness of previous approval conditions.

Any significant change to the decision framework should be documented and authorized.

## 13. Conclusion

This framework establishes a consistent method for deciding whether proposed AI use cases should be approved, conditionally approved, rejected, or deferred.

It combines score-based evaluation with mandatory governance gates, specialist reviews, escalation procedures, and documented decision authority.

The central principle is that AI use cases must demonstrate not only business value and technical feasibility but also responsible, secure, lawful, and accountable implementation.

A high evaluation score must never override a mandatory requirement or an unacceptable unresolved risk.