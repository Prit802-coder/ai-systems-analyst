# Data Readiness and Privacy Assessment Framework

## 1. Purpose

The Data Readiness and Privacy Assessment Framework evaluates whether the data required for a proposed AI use case is available, appropriate, reliable, sufficiently representative, and managed in accordance with applicable privacy and data protection requirements.

Data is a critical component of AI systems. Poor-quality, incomplete, biased, unauthorized, or inadequately protected data can lead to inaccurate predictions, unfair outcomes, privacy violations, and operational failures.

This framework establishes a consistent assessment method to identify data-related limitations and privacy concerns before an AI initiative is approved.

## 2. Assessment Objectives

The objectives are to:

1. Determine whether the required data is available and accessible.
2. Evaluate data quality, accuracy, completeness, and consistency.
3. Assess whether the data is relevant to the intended AI purpose.
4. Identify potential bias and representativeness issues.
5. Evaluate data ownership, collection sources, and usage permissions.
6. Identify personal and sensitive information.
7. Assess data privacy, protection, storage, retention, and deletion requirements.
8. Identify data-related risks and necessary mitigation measures.
9. Determine whether the proposed AI use case meets organizational data governance requirements.

## 3. Data Readiness Assessment Dimensions

The assessment uses six dimensions with a total weight of 100%.

| Assessment Dimension | Weight |
|---|---:|
| Data Availability and Accessibility | 20% |
| Data Quality and Completeness | 20% |
| Data Relevance and Representativeness | 15% |
| Data Ownership and Usage Rights | 15% |
| Data Governance and Lifecycle Management | 15% |
| Data Security and Privacy Readiness | 15% |
| **Total** | **100%** |

### 3.1 Data Availability and Accessibility – 20%

Evaluate whether the data required for the proposed AI solution exists and can be accessed.

Consider:

- Availability of required datasets.
- Data source identification.
- Accessibility of internal and external data.
- Availability of historical and real-time data, where necessary.
- Data collection requirements.
- Availability of data in usable formats.
- Dependencies on external data providers.

### 3.2 Data Quality and Completeness – 20%

Evaluate whether the available data is sufficiently accurate and reliable.

Consider:

- Accuracy of records.
- Completeness of datasets.
- Consistency across different sources.
- Duplicate or outdated records.
- Missing values.
- Data labeling quality, where applicable.
- Data validation and cleaning requirements.
- Frequency of data updates.

### 3.3 Data Relevance and Representativeness – 15%

Evaluate whether the data is appropriate for the intended AI purpose.

Consider:

- Relevance to the intended business problem.
- Representation of the intended user population.
- Potentially underrepresented groups.
- Historical bias in datasets.
- Whether the data reflects current conditions.
- Suitability of training, validation, and testing datasets.
- Potential differences between development data and real-world usage data.

### 3.4 Data Ownership and Usage Rights – 15%

Evaluate whether the organization has appropriate authority and permission to use the data.

Consider:

- Identification of data owners.
- Original data collection purpose.
- Contractual restrictions.
- Third-party data licensing.
- Consent or other applicable legal basis, where required.
- Restrictions on sharing or transferring data.
- Permitted use for AI training, testing, and inference.
- Vendor data usage and retention practices.

### 3.5 Data Governance and Lifecycle Management – 15%

Evaluate whether appropriate data management processes exist.

Consider:

- Data classification.
- Data access approval.
- Data quality monitoring.
- Data retention periods.
- Data deletion procedures.
- Data version control.
- Data lineage and traceability.
- Data sharing procedures.
- Accountability for data management.

### 3.6 Data Security and Privacy Readiness – 15%

Evaluate whether the data can be protected against unauthorized access, disclosure, misuse, or loss.

Consider:

- Identification of personal and sensitive information.
- Data minimization.
- Encryption during storage and transmission.
- Role-based access controls.
- Data masking or anonymization, where appropriate.
- Secure data storage.
- Third-party data processing.
- Privacy impact assessment requirements.
- Data breach response procedures.

Specialist privacy and cybersecurity reviews must be conducted where required.

## 4. Data Readiness Rating Scale

Each dimension receives a rating from 1 to 5.

| Rating | Classification | Description |
|---|---|---|
| 1 | Very Poor | Major data limitations; essential requirements are not met. |
| 2 | Poor | Significant data gaps or management weaknesses exist. |
| 3 | Moderate | Data is partially ready but requires improvements. |
| 4 | Good | Data requirements are largely satisfied with manageable gaps. |
| 5 | Excellent | Strong data readiness supported by appropriate evidence. |

If sufficient information is unavailable, the reviewer must record the dimension as **Pending Assessment** rather than assigning an unsupported score.

## 5. Scoring Methodology

Each dimension is evaluated using its assigned weight.

**Formula:**

Weighted Score = (Assigned Rating / 5) × Dimension Weight

The total data readiness score is calculated by adding the weighted scores of all six dimensions.

### Illustrative Example

| Assessment Dimension | Weight | Rating | Weighted Score |
|---|---:|---:|---:|
| Data Availability and Accessibility | 20% | 4 | 16 |
| Data Quality and Completeness | 20% | 3 | 12 |
| Data Relevance and Representativeness | 15% | 3 | 9 |
| Data Ownership and Usage Rights | 15% | 4 | 12 |
| Data Governance and Lifecycle Management | 15% | 3 | 9 |
| Data Security and Privacy Readiness | 15% | 4 | 12 |
| **Total** | **100%** | | **70/100** |

**Illustrative interpretation:** The proposal receives a data readiness score of 70/100. The data appears reasonably usable, but improvements are needed in data quality, representativeness, and governance.

This is an illustrative scoring example, not an assessment of an actual organization.

## 6. Data Readiness Classification

| Score Range | Classification | Interpretation |
|---|---|---|
| 85–100 | Very High | Strong data readiness. |
| 70–84 | High | Data is largely ready with manageable improvements. |
| 50–69 | Moderate | Significant data improvements are required. |
| 30–49 | Low | Major data limitations exist. |
| 20–29 | Very Low | Data readiness is critically inadequate. |

These ranges assume all six assessment dimensions have been evaluated.

## 7. Mandatory Data and Privacy Review Checks

A high numerical score must not override mandatory data protection or privacy requirements.

The following questions require explicit review:

1. Has the source of the data been identified?
2. Is the proposed data use permitted?
3. Have applicable consent or other legal-basis requirements been evaluated?
4. Does the dataset contain personal or sensitive information?
5. Are data collection and processing purposes clearly defined?
6. Are data retention and deletion requirements established?
7. Are appropriate access controls and security measures available?
8. Have potential bias and representativeness concerns been examined?
9. Are third-party data sharing arrangements understood?
10. Is a privacy impact assessment or other specialist review required?

Unresolved critical privacy, legal, or data security issues must be escalated and addressed before the relevant processing or deployment is authorized.

## 8. Data and Privacy Evidence Requirements

Reviewers should request appropriate evidence, including:

- Data inventory.
- Data source documentation.
- Data ownership records.
- Data dictionaries and schemas.
- Data quality reports.
- Data validation results.
- Dataset sampling and representativeness analysis.
- Data collection notices and consent records, where applicable.
- Data processing agreements.
- Data retention and deletion policies.
- Data access control documentation.
- Privacy impact assessments, where required.
- Data security assessment findings.
- Third-party data provider documentation.

Evidence must be recorded with its source, date, and review status.

## 9. Assessment Outcomes

The reviewer must recommend one of the following outcomes:

| Outcome | Meaning |
|---|---|
| Data Ready | Data requirements are sufficiently satisfied for the proposed next stage. |
| Conditionally Ready | Data can be used after specified improvements and conditions are completed. |
| Not Currently Ready | Major data limitations prevent the proposed use at present. |
| Further Assessment Required | Additional data investigation or specialist review is necessary. |

A Data Ready outcome does not independently authorize personal data processing or production deployment.

## 10. Data and Privacy Assessment Record

Each proposal must have a documented assessment containing:

- Proposal ID and name.
- Assessment date.
- Data reviewer.
- Data sources.
- Data ownership details.
- Data classification.
- Assessment dimension ratings.
- Weighted data readiness score.
- Data quality findings.
- Data bias and representativeness findings.
- Privacy and security concerns.
- Evidence reviewed.
- Required corrective actions.
- Outstanding specialist reviews.
- Final assessment recommendation.
- Reviewer comments.

## 11. Governance and Review Responsibilities

Relevant responsibilities include:

- Data Owner: Confirms data availability, ownership, quality, and permitted access.
- Data Governance Team: Reviews data classification, lineage, quality, and lifecycle management.
- Privacy Officer: Reviews personal data processing and applicable privacy requirements.
- Cybersecurity Team: Reviews data security controls and protection measures.
- AI/Technical Lead: Evaluates technical data requirements and integration.
- Legal and Compliance Team: Reviews applicable legal obligations and contractual restrictions.
- AI Governance Committee: Considers assessment findings as part of the overall AI approval decision.

Actual responsibilities and approval authority must be confirmed by the organization.

## 12. Limitations

This framework provides a preliminary, structured data readiness and privacy assessment.

It does not replace:

- Detailed privacy impact assessments.
- Legal advice or regulatory interpretation.
- Cybersecurity audits.
- Data quality testing.
- Algorithmic bias and fairness testing.
- Formal data protection approvals.
- Contractual and vendor assessments.

Applicable legal requirements depend on the organization's location, industry, data subjects, and intended processing activities.

## 13. Conclusion

The Data Readiness and Privacy Assessment Framework provides a consistent approach for evaluating whether the data supporting an AI initiative is suitable, reliable, appropriately governed, and adequately protected.

It helps organizations identify data limitations and privacy concerns before implementation, supporting responsible AI development and informed governance decisions.