# AI Risk Assessment Framework

## 1. Purpose

The AI Risk Assessment Framework establishes a structured method for identifying, analyzing, evaluating, and documenting risks associated with proposed AI use cases.

AI systems can introduce risks affecting individuals, organizations, customers, employees, and society. These risks may arise from inaccurate outputs, algorithmic bias, privacy violations, cybersecurity weaknesses, inadequate human oversight, or unintended system behavior.

This framework helps organizations understand potential AI-related risks before approving, developing, or deploying an AI solution.

It supports informed governance decisions and encourages responsible AI adoption throughout the AI system lifecycle.

## 2. Assessment Objectives

The objectives are to:

1. Identify potential risks associated with proposed AI initiatives.
2. Categorize risks into consistent risk domains.
3. Evaluate the likelihood and potential impact of identified risks.
4. Determine the overall risk severity.
5. Identify appropriate risk mitigation measures.
6. Establish accountability for managing identified risks.
7. Define risk acceptance and escalation requirements.
8. Recommend whether a proposal should proceed, proceed conditionally, be deferred, or be rejected.

## 3. AI Risk Categories

Each proposal must be examined across the following risk categories.

### 3.1 Accuracy and Reliability Risk

Evaluate the possibility that an AI system may produce incorrect, inconsistent, incomplete, or unreliable outputs.

Examples:

- Incorrect predictions.
- Hallucinated or fabricated information.
- Poor performance on unfamiliar inputs.
- Model degradation over time.
- Unreliable recommendations.

### 3.2 Bias and Fairness Risk

Evaluate the possibility that an AI system may produce unfair or discriminatory outcomes.

Examples:

- Biased training datasets.
- Unequal performance across demographic groups.
- Discriminatory recommendations.
- Historical bias reproduced by an AI model.
- Unfair access to services or opportunities.

### 3.3 Privacy and Data Protection Risk

Evaluate risks arising from the collection, processing, storage, sharing, or disclosure of information.

Examples:

- Unauthorized processing of personal data.
- Exposure of confidential information.
- Excessive data collection.
- Inadequate data retention practices.
- Unauthorized third-party data sharing.

### 3.4 Cybersecurity Risk

Evaluate the possibility that malicious actors or security weaknesses may compromise an AI system.

Examples:

- Unauthorized access.
- Data poisoning.
- Prompt injection.
- Model or API exploitation.
- Data leakage.
- Compromised third-party AI services.

### 3.5 Legal and Regulatory Risk

Evaluate whether the proposed AI system may create legal or regulatory exposure.

Examples:

- Non-compliance with applicable data protection requirements.
- Intellectual property violations.
- Discriminatory decision-making.
- Inadequate documentation.
- Failure to meet sector-specific obligations.

### 3.6 Operational and Business Risk

Evaluate the possibility that the AI system may disrupt business operations or fail to deliver its intended benefits.

Examples:

- System downtime.
- Unexpected operational costs.
- Vendor dependency.
- Integration failures.
- Inadequate technical support.
- Poor user adoption.

### 3.7 Human Oversight and Accountability Risk

Evaluate whether humans can appropriately supervise AI outputs and remain accountable for important decisions.

Examples:

- Excessive dependence on automated decisions.
- Lack of human review.
- Unclear responsibility for AI errors.
- Inability to challenge AI-generated decisions.
- Inadequate escalation procedures.

### 3.8 Safety and Societal Impact Risk

Evaluate whether an AI system may cause physical, psychological, social, or broader societal harm.

Examples:

- Unsafe recommendations.
- Harmful automated decisions.
- Manipulative outputs.
- Negative effects on vulnerable populations.
- Inappropriate use in high-impact situations.

## 4. Risk Identification Process

The reviewer should follow these activities:

1. Understand the intended purpose of the AI system.
2. Identify affected individuals and stakeholders.
3. Examine the data used by the system.
4. Understand the AI model and its limitations.
5. Review the proposed deployment environment.
6. Identify possible failure scenarios.
7. Consider misuse and unintended use.
8. Record each identified risk.
9. Identify existing controls and safeguards.
10. Determine whether additional risk analysis is required.

Risks must be documented using clear descriptions rather than vague labels.

## 5. Risk Assessment Methodology

Each identified risk is evaluated using two dimensions:

### 5.1 Likelihood

Likelihood measures how probable it is that a risk will occur.

| Score | Level | Description |
|---|---|---|
| 1 | Rare | Highly unlikely under expected operating conditions. |
| 2 | Unlikely | Possible but not expected in normal circumstances. |
| 3 | Possible | Could reasonably occur. |
| 4 | Likely | Expected to occur in some circumstances. |
| 5 | Almost Certain | Expected to occur frequently or repeatedly. |

### 5.2 Impact

Impact measures the potential consequences if the risk occurs.

| Score | Level | Description |
|---|---|---|
| 1 | Insignificant | Minimal disruption or harm. |
| 2 | Minor | Limited impact requiring manageable corrective action. |
| 3 | Moderate | Noticeable harm or operational disruption. |
| 4 | Major | Serious harm, significant financial loss, or substantial disruption. |
| 5 | Severe | Critical harm, major legal exposure, or potentially irreversible consequences. |

Impact should consider affected individuals, business operations, financial consequences, legal exposure, and wider societal effects.

## 6. Risk Scoring Formula

The initial risk score is calculated using:

**Risk Score = Likelihood × Impact**

The minimum possible score is 1 and the maximum possible score is 25.

### Risk Classification

| Score | Risk Level | Required Response |
|---|---|---|
| 1–4 | Low | Document and monitor the risk. |
| 5–9 | Moderate | Implement appropriate controls and monitor. |
| 10–16 | High | Require documented mitigation and governance review. |
| 17–25 | Critical | Escalate for urgent review; do not proceed without an authorized decision and adequate controls. |

These thresholds are a proposed assessment methodology and must be calibrated to the organization's risk appetite and applicable obligations.

## 7. Risk Assessment Example

**Example: AI Recruitment Screening System**

| Risk ID | Risk Description | Category | Likelihood | Impact | Risk Score | Level |
|---|---|---|---:|---:|---:|---|
| R-01 | Historical recruitment data may reproduce unfair selection patterns. | Bias and Fairness | 4 | 5 | 20 | Critical |
| R-02 | Candidate personal information may be exposed. | Privacy | 3 | 5 | 15 | High |
| R-03 | The system may incorrectly rank qualified candidates. | Accuracy | 3 | 4 | 12 | High |
| R-04 | Unauthorized users may access candidate records. | Cybersecurity | 2 | 5 | 10 | High |
| R-05 | Recruiters may rely excessively on automated recommendations. | Human Oversight | 3 | 4 | 12 | High |

This is an illustrative example. The ratings must be supported by evidence during an actual assessment.

## 8. Risk Mitigation and Control Planning

For each identified risk, the reviewer must document an appropriate mitigation strategy.

Possible strategies include:

- Avoid the risk by changing or removing the proposed AI functionality.
- Reduce the likelihood through preventive controls.
- Reduce the impact through protective measures.
- Transfer or share specific responsibilities where appropriate.
- Accept the remaining risk only through authorized governance procedures.

### Example Mitigation Measures

| Risk Category | Possible Mitigation Measures |
|---|---|
| Accuracy and Reliability | Validation testing, performance monitoring, human review. |
| Bias and Fairness | Representative datasets, bias testing, fairness monitoring. |
| Privacy | Data minimization, access controls, privacy assessments. |
| Cybersecurity | Security testing, encryption, monitoring, secure APIs. |
| Legal and Regulatory | Legal review, documentation, compliance checks. |
| Operational | Backup arrangements, incident response, service monitoring. |
| Human Oversight | Human approval, escalation procedures, clear accountability. |
| Safety and Societal Impact | Safety testing, restrictions, human supervision, impact assessments. |

Mitigation measures must be specific to the identified risk. A general statement such as "improve security" is not sufficient.

## 9. Residual Risk Assessment

Residual risk is the risk that remains after mitigation measures are implemented.

For each risk, reviewers must record:

- Initial likelihood.
- Initial impact.
- Initial risk score.
- Existing controls.
- Additional mitigation measures.
- Control owner.
- Implementation status.
- Residual likelihood.
- Residual impact.
- Residual risk score.
- Residual risk acceptance decision.

A reduction in risk score must be justified by evidence that the controls are implemented and effective. Planned controls must not automatically be treated as completed controls.

## 10. Risk Treatment Outcomes

Each risk must receive one of the following treatment outcomes:

| Outcome | Meaning |
|---|---|
| Mitigate | Implement controls to reduce the risk. |
| Avoid | Change or discontinue the activity creating the risk. |
| Transfer or Share | Allocate specific risk responsibilities through appropriate arrangements. |
| Accept | Formally accept the remaining risk through authorized governance. |
| Escalate | Refer the risk to an appropriate authority for further review. |

Risk acceptance must never override mandatory legal, regulatory, safety, or security requirements.

## 11. Risk Assessment Record

Each AI proposal must maintain a documented risk register containing:

- Proposal ID and name.
- Risk ID.
- Risk description.
- Risk category.
- Affected stakeholders.
- Potential consequences.
- Likelihood rating.
- Impact rating.
- Initial risk score.
- Risk classification.
- Existing controls.
- Proposed mitigation measures.
- Responsible risk owner.
- Mitigation implementation status.
- Residual likelihood.
- Residual impact.
- Residual risk score.
- Review date.
- Risk acceptance or escalation decision.
- Reviewer comments.

## 12. Governance and Review Responsibilities

Relevant responsibilities include:

- AI Use-Case Owner: Provides proposal details and supports risk identification.
- AI/Technical Lead: Evaluates technical and model-related risks.
- Data Owner: Identifies data-related risks.
- Privacy Officer: Reviews privacy and data protection risks.
- Cybersecurity Team: Evaluates cybersecurity threats and controls.
- Legal and Compliance Team: Reviews applicable legal and regulatory risks.
- Domain Subject Matter Expert: Evaluates domain-specific consequences.
- AI Governance Committee: Reviews significant risks and determines governance outcomes within its authority.
- Risk Owner: Takes responsibility for tracking and managing assigned risks.

Actual responsibilities and risk acceptance authority must be established by the organization.

## 13. Review and Monitoring

Risk assessment should not be treated as a one-time activity.

It should be revisited:

- Before major development or deployment milestones.
- When the AI model or data changes significantly.
- When the intended purpose changes.
- When new vulnerabilities are identified.
- After significant incidents or failures.
- When applicable legal or regulatory requirements change.
- During periodic operational reviews.

## 14. Limitations

This framework provides a structured preliminary AI risk assessment methodology.

It does not replace:

- Specialist safety assessments.
- Detailed cybersecurity testing.
- Formal privacy impact assessments.
- Legal and regulatory advice.
- Domain-specific risk analysis.
- Independent model validation.
- Organizational enterprise risk management.

Risk ratings are estimates based on available information and should be reviewed as additional evidence becomes available.

## 15. Conclusion

The AI Risk Assessment Framework provides a consistent approach for identifying, evaluating, prioritizing, and managing risks associated with AI initiatives.

By combining risk identification, likelihood and impact scoring, mitigation planning, residual risk evaluation, and governance responsibilities, the framework supports responsible AI adoption and informed organizational decision-making.