## 1. Introduction

Risk mitigation and control development is an important stage of the AI risk management process.

In the previous steps, we identified 25 potential risks associated with the proposed Nexlevr AI customer support deployment, evaluated their severity, and documented them in a structured Risk Register.

The objective of this step is to develop practical security, operational, technical, and governance controls to reduce the likelihood and potential impact of these risks.

Instead of providing generic recommendations, this stage defines specific controls, their implementation approaches, responsible owners, and measurable effectiveness criteria.

### Objectives

1. Develop practical mitigation controls for all 25 identified risks.
2. Classify controls as Preventive, Detective, or Corrective.
3. Define how each control should be implemented.
4. Assign responsibility for control management.
5. Establish measurable control effectiveness criteria.
6. Prioritize controls based on inherent risk severity.
7. Establish a foundation for residual risk assessment.

**Scenario:** Fictional Nexlevr AI customer support deployment.

**Document Status:** Proposed control design. No control is considered implemented or effective until its deployment and operation have been verified.

---

## 2. Control Classification Methodology

The proposed controls are divided into three major categories.

### 2.1 Preventive Controls

Preventive controls are designed to prevent security incidents, operational failures, and AI-related risks before they occur.

Examples:

- Multi-factor authentication.
- Role-based access control.
- Input validation.
- Data encryption.
- Prompt injection defenses.

### 2.2 Detective Controls

Detective controls identify suspicious activities, security incidents, system abnormalities, and AI performance problems.

Examples:

- Security monitoring.
- Audit logging.
- Anomaly detection.
- AI response evaluation.
- Vulnerability scanning.

### 2.3 Corrective Controls

Corrective controls help organizations respond to incidents, restore normal operations, and minimize damage.

Examples:

- Incident response procedures.
- Account recovery.
- Data restoration.
- System rollback.
- Human escalation.

---

## 3. Detailed Risk Mitigation Controls

# R01 – AI Hallucination

**Risk Category:** AI Performance

**Risk Level:** High

### Control CTL-001 – Grounded AI Response Validation

**Control Type:** Preventive

**Control Description:**

The AI assistant should generate factual responses using approved and verified knowledge sources rather than relying entirely on internally generated information.

**Implementation Approach:**

1. Implement Retrieval-Augmented Generation (RAG).
2. Connect the AI assistant to an approved knowledge base.
3. Require supporting sources for factual answers.
4. Introduce uncertainty detection.
5. Escalate high-impact or uncertain queries to human agents.

**Responsible Owner:** AI Engineering Lead

**Effectiveness Criteria:**

- Responses should be evaluated against verified reference answers.
- Unsupported factual claims should be identified through testing.
- Uncertain queries should trigger appropriate fallback behavior.

**Control Priority:** High

---

# R02 – Inaccurate Knowledge Retrieval

**Risk Category:** AI Performance

**Risk Level:** High

### Control CTL-002 – Knowledge Base Quality Management

**Control Type:** Preventive and Detective

**Control Description:**

The organization should maintain a verified, structured, and regularly updated knowledge base to ensure that the AI assistant retrieves relevant and accurate information.

**Implementation Approach:**

1. Establish an approved document repository.
2. Implement document version control.
3. Remove outdated and duplicate documents.
4. Evaluate retrieval relevance using test queries.
5. Introduce periodic knowledge-base quality reviews.

**Responsible Owner:** AI Product Manager

**Effectiveness Criteria:**

- Retrieval relevance should be measured using a predefined test dataset.
- Outdated documents should be identified and reviewed.
- Retrieval failures should be recorded and investigated.

**Control Priority:** High

---

# R03 – Context Misinterpretation

**Risk Category:** AI Performance

**Risk Level:** High

### Control CTL-003 – Conversational Context Validation

**Control Type:** Preventive

**Control Description:**

The AI assistant should validate customer intent and maintain appropriate conversation context to reduce misunderstandings and irrelevant responses.

**Implementation Approach:**

1. Implement intent classification.
2. Maintain relevant conversation context.
3. Introduce clarification questions for ambiguous queries.
4. Test multi-turn conversations.
5. Escalate unresolved queries to human agents.

**Responsible Owner:** AI Engineering Lead

**Effectiveness Criteria:**

- Intent classification accuracy should be evaluated.
- Multi-turn conversation tests should be performed.
- Ambiguous queries should trigger clarification rather than unsupported assumptions.

**Control Priority:** High

---

# R04 – Inconsistent Responses

**Risk Category:** AI Performance

**Risk Level:** Medium

### Control CTL-004 – AI Response Consistency Testing

**Control Type:** Detective and Preventive

**Control Description:**

The organization should regularly evaluate AI responses to ensure that similar customer queries receive consistent and policy-compliant answers.

**Implementation Approach:**

1. Establish standardized system instructions.
2. Create a test dataset containing frequently asked questions.
3. Compare responses across repeated test executions.
4. Introduce automated regression testing.
5. Review significant response variations.

**Responsible Owner:** Quality Assurance Lead

**Effectiveness Criteria:**

- Response consistency should be measured using predefined evaluation criteria.
- Regression tests should be performed after model or prompt changes.
- Significant inconsistencies should generate investigation records.

**Control Priority:** Medium

---

# R05 – Sensitive Data Leakage

**Risk Category:** Data Privacy

**Risk Level:** High

### Control CTL-005 – Sensitive Data Loss Prevention

**Control Type:** Preventive and Detective

**Control Description:**

The AI platform should identify, restrict, and prevent unauthorized disclosure of confidential business information and sensitive organizational data.

**Implementation Approach:**

1. Classify organizational information according to sensitivity.
2. Implement Data Loss Prevention (DLP) mechanisms.
3. Apply output filtering and sensitive information detection.
4. Enforce access restrictions.
5. Monitor suspicious data disclosure attempts.

**Responsible Owner:** Data Protection Officer

**Effectiveness Criteria:**

- Sensitive information detection should be tested using controlled test cases.
- Unauthorized disclosure attempts should be logged.
- DLP alerts should be reviewed and investigated.

**Control Priority:** High

---

# R06 – Personal Data Exposure

**Risk Category:** Data Privacy

**Risk Level:** High

### Control CTL-006 – Personal Data Protection Framework

**Control Type:** Preventive and Detective

**Control Description:**

The organization should implement privacy protection mechanisms to ensure that personal information is collected, processed, stored, and accessed appropriately.

**Implementation Approach:**

1. Apply data minimization principles.
2. Encrypt personal data during storage and transmission.
3. Implement role-based access restrictions.
4. Mask or anonymize personal information where appropriate.
5. Conduct periodic privacy assessments.

**Responsible Owner:** Data Protection Officer

**Effectiveness Criteria:**

- Access to personal information should be restricted to authorized users.
- Encryption configurations should be verified.
- Privacy assessment findings should be tracked and resolved.

**Control Priority:** High

---

# R07 – Excessive Data Retention

**Risk Category:** Data Privacy

**Risk Level:** High

### Control CTL-007 – Data Retention and Deletion Management

**Control Type:** Preventive and Corrective

**Control Description:**

The organization should establish data retention policies that define how long customer conversations, personal information, and other records may be stored.

**Implementation Approach:**

1. Define retention periods for different data categories.
2. Establish data lifecycle management procedures.
3. Implement automated deletion where appropriate.
4. Review stored customer information periodically.
5. Document retention exceptions and legal requirements.

**Responsible Owner:** Data Protection Officer

**Effectiveness Criteria:**

- Retention policies should be documented and approved.
- Automated deletion should be tested.
- Records exceeding approved retention periods should be identified and handled appropriately.

**Control Priority:** High

---

# R08 – Third-Party Data Exposure

**Risk Category:** Data Privacy

**Risk Level:** High

### Control CTL-008 – Third-Party Data Protection Assessment

**Control Type:** Preventive and Detective

**Control Description:**

External AI providers, cloud platforms, and integration vendors should undergo security and privacy assessments before receiving organizational or customer information.

**Implementation Approach:**

1. Conduct vendor security assessments.
2. Review data-processing agreements.
3. Evaluate encryption and access management practices.
4. Establish restrictions on data sharing and secondary usage.
5. Monitor vendor security and privacy incidents.

**Responsible Owner:** Vendor Risk Manager

**Effectiveness Criteria:**

- Critical vendors should have completed security assessments.
- Relevant contractual security requirements should be documented.
- Vendor-related security findings should be tracked.

**Control Priority:** High

---

# R09 – Prompt Injection

**Risk Category:** Cybersecurity

**Risk Level:** Critical

### Control CTL-009 – AI Prompt Injection Protection Framework

**Control Type:** Preventive, Detective, and Corrective

**Control Description:**

The AI platform should implement layered security controls to prevent malicious instructions from manipulating the AI assistant, exposing sensitive information, or triggering unauthorized actions.

**Implementation Approach:**

1. Separate trusted system instructions from untrusted user inputs and retrieved content.
2. Treat external documents and retrieved information as untrusted data.
3. Implement prompt injection detection and adversarial testing.
4. Restrict AI-connected tools using least-privilege permissions.
5. Require human approval for sensitive or high-impact actions.
6. Monitor unusual AI behavior and suspicious tool requests.
7. Establish procedures to disable compromised workflows and investigate incidents.

**Responsible Owner:** Chief Information Security Officer (CISO)

**Effectiveness Criteria:**

- Conduct regular prompt injection red-team exercises.
- Evaluate whether malicious inputs can bypass security restrictions.
- Verify that unauthorized tool actions are blocked.
- Record and investigate detected prompt injection attempts.
- Test incident response procedures.

**Control Priority:** Critical – Immediate

---

# R10 – Unauthorized Access

**Risk Category:** Cybersecurity

**Risk Level:** High

### Control CTL-010 – Identity and Access Management

**Control Type:** Preventive and Detective

**Control Description:**

The organization should restrict access to the AI platform, administrative interfaces, customer information, and connected systems to authorized individuals.

**Implementation Approach:**

1. Implement Multi-Factor Authentication (MFA).
2. Apply Role-Based Access Control (RBAC).
3. Enforce least-privilege permissions.
4. Monitor authentication activities.
5. Conduct periodic access reviews.

**Responsible Owner:** Chief Information Security Officer

**Effectiveness Criteria:**

- MFA should be enforced for privileged accounts.
- Unauthorized access attempts should be logged.
- Access permissions should be reviewed periodically.

**Control Priority:** High

---

# R11 – API Security Vulnerability

**Risk Category:** Cybersecurity

**Risk Level:** High

### Control CTL-011 – Secure API Management

**Control Type:** Preventive and Detective

**Control Description:**

All APIs connecting the AI assistant with external services, databases, and internal applications should follow secure development and communication practices.

**Implementation Approach:**

1. Implement secure API authentication and authorization.
2. Validate incoming requests.
3. Apply rate limiting.
4. Securely store and rotate API credentials.
5. Conduct vulnerability assessments.
6. Monitor abnormal API traffic.

**Responsible Owner:** Application Security Lead

**Effectiveness Criteria:**

- API authentication should be tested.
- Vulnerability findings should be tracked.
- Rate-limiting mechanisms should be verified.
- Suspicious API activity should generate alerts.

**Control Priority:** High

---

# R12 – Account Compromise

**Risk Category:** Cybersecurity

**Risk Level:** High

### Control CTL-012 – Account Security and Compromise Detection

**Control Type:** Preventive, Detective, and Corrective

**Control Description:**

The organization should protect user and administrator accounts against credential theft, phishing, and unauthorized account takeover.

**Implementation Approach:**

1. Enforce MFA.
2. Apply secure password policies.
3. Implement suspicious login detection.
4. Monitor unusual account activities.
5. Establish account recovery and session revocation procedures.

**Responsible Owner:** Identity and Access Management Lead

**Effectiveness Criteria:**

- MFA coverage should be monitored.
- Suspicious login attempts should generate alerts.
- Compromised account recovery procedures should be tested.

**Control Priority:** High

---

# R13 – Malicious Document Injection

**Risk Category:** Cybersecurity

**Risk Level:** High

### Control CTL-013 – Secure Document Ingestion

**Control Type:** Preventive and Detective

**Control Description:**

Documents uploaded to or processed by the AI system should undergo validation and security checks before being added to the knowledge base or used during AI interactions.

**Implementation Approach:**

1. Validate uploaded file types and formats.
2. Scan files for malicious content.
3. Treat extracted document instructions as untrusted content.
4. Implement controlled document ingestion.
5. Test document-processing workflows against indirect prompt injection.

**Responsible Owner:** Application Security Lead

**Effectiveness Criteria:**

- Invalid or malicious test documents should be detected or rejected.
- Document ingestion activities should be logged.
- Indirect prompt injection tests should be conducted.

**Control Priority:** High

---

# R14 – System Downtime

**Risk Category:** Operational

**Risk Level:** High

### Control CTL-014 – System Availability and Disaster Recovery

**Control Type:** Preventive, Detective, and Corrective

**Control Description:**

The organization should implement infrastructure monitoring, backup mechanisms, and disaster recovery procedures to maintain the availability of AI customer support services.

**Implementation Approach:**

1. Establish infrastructure health monitoring.
2. Implement backup and recovery mechanisms.
3. Define Recovery Time Objectives (RTO).
4. Define Recovery Point Objectives (RPO).
5. Maintain alternative human support channels.
6. Conduct disaster recovery exercises.

**Responsible Owner:** IT Operations Manager

**Effectiveness Criteria:**

- Availability should be monitored against approved service targets.
- Backups should be tested through restoration exercises.
- Recovery procedures should be tested against defined RTO and RPO targets.

**Control Priority:** High

---

# R15 – Third-Party Service Failure

**Risk Category:** Operational

**Risk Level:** High

### Control CTL-015 – Third-Party Service Resilience

**Control Type:** Preventive, Detective, and Corrective

**Control Description:**

The organization should establish contingency mechanisms to reduce dependency-related disruptions caused by external AI providers, cloud services, and other critical vendors.

**Implementation Approach:**

1. Evaluate third-party service reliability.
2. Establish appropriate Service Level Agreements (SLAs).
3. Monitor external service availability.
4. Design fallback mechanisms where technically and contractually feasible.
5. Maintain vendor incident escalation procedures.

**Responsible Owner:** Vendor Risk Manager

**Effectiveness Criteria:**

- Critical vendor availability should be monitored.
- SLA violations should be documented.
- Fallback procedures should be tested.

**Control Priority:** High

---

# R16 – Performance Degradation

**Risk Category:** Operational

**Risk Level:** Medium

### Control CTL-016 – AI Performance Monitoring

**Control Type:** Preventive and Detective

**Control Description:**

The AI platform should be monitored continuously to identify performance degradation, excessive response latency, and resource utilization problems.

**Implementation Approach:**

1. Conduct load and stress testing.
2. Monitor AI response latency.
3. Track API response times.
4. Implement infrastructure scaling mechanisms.
5. Establish performance alerts.

**Responsible Owner:** IT Operations Manager

**Effectiveness Criteria:**

- Response latency should be measured against predefined targets.
- Load tests should evaluate expected peak traffic.
- Performance alerts should be tested.

**Control Priority:** Medium

---

# R17 – Integration Failure

**Risk Category:** Operational

**Risk Level:** High

### Control CTL-017 – Integration Reliability Management

**Control Type:** Preventive, Detective, and Corrective

**Control Description:**

The organization should validate and monitor integrations between the AI assistant and connected CRM, ticketing, database, and business applications.

**Implementation Approach:**

1. Conduct integration testing before deployment.
2. Implement API compatibility checks.
3. Introduce appropriate retry and error-handling mechanisms.
4. Monitor integration failures.
5. Maintain version-controlled integration configurations.

**Responsible Owner:** Integration Manager

**Effectiveness Criteria:**

- Critical integration workflows should pass defined test cases.
- Integration failures should generate alerts.
- Recovery and retry mechanisms should be tested.

**Control Priority:** High

---

# R18 – Lack of Human Oversight

**Risk Category:** Governance

**Risk Level:** High

### Control CTL-018 – Human-in-the-Loop Governance

**Control Type:** Preventive and Corrective

**Control Description:**

The organization should introduce human supervision for sensitive, uncertain, high-impact, or exceptional AI-generated customer support interactions.

**Implementation Approach:**

1. Define situations requiring human intervention.
2. Establish escalation workflows.
3. Require human approval for high-impact actions.
4. Provide human agents with relevant interaction context.
5. Review escalated conversations periodically.

**Responsible Owner:** Customer Support Manager

**Effectiveness Criteria:**

- Human escalation workflows should be tested.
- High-impact actions should follow approval requirements.
- Escalation records should be reviewed.

**Control Priority:** High

---

# R19 – Unclear Accountability

**Risk Category:** Governance

**Risk Level:** Medium

### Control CTL-019 – AI Accountability Framework

**Control Type:** Preventive

**Control Description:**

The organization should establish documented responsibilities and accountability for AI system management, risk ownership, incident response, and operational decisions.

**Implementation Approach:**

1. Define AI governance responsibilities.
2. Assign risk owners.
3. Establish an accountability matrix.
4. Document incident escalation responsibilities.
5. Conduct periodic governance reviews.

**Responsible Owner:** AI Governance Manager

**Effectiveness Criteria:**

- All identified risks should have assigned owners.
- Governance responsibilities should be documented.
- Accountability reviews should be conducted periodically.

**Control Priority:** Medium

---

# R20 – Inadequate Audit Logging

**Risk Category:** Governance

**Risk Level:** High

### Control CTL-020 – Centralized Audit Logging and Monitoring

**Control Type:** Detective

**Control Description:**

The organization should maintain centralized, protected, and reviewable records of important AI interactions, security events, administrative activities, and system operations.

**Implementation Approach:**

1. Implement centralized logging.
2. Record important authentication and administrative events.
3. Log relevant AI tool calls and system actions.
4. Protect logs against unauthorized modification.
5. Establish retention and review procedures.
6. Introduce security monitoring and alerting.

**Responsible Owner:** Chief Information Security Officer

**Effectiveness Criteria:**

- Critical system events should be logged.
- Log integrity should be tested.
- Security alerts should be reviewed.
- Audit records should support incident investigations.

**Control Priority:** High

---

# R21 – Algorithmic Bias

**Risk Category:** Ethical

**Risk Level:** High

### Control CTL-021 – AI Fairness and Bias Evaluation

**Control Type:** Preventive and Detective

**Control Description:**

The AI system should undergo fairness evaluations to identify and reduce discriminatory or biased behavior across different customer groups and interaction scenarios.

**Implementation Approach:**

1. Evaluate knowledge and training datasets where available.
2. Create fairness testing scenarios.
3. Compare responses across representative customer groups.
4. Review potentially discriminatory outputs.
5. Establish procedures for correcting identified biases.

**Responsible Owner:** AI Governance Manager

**Effectiveness Criteria:**

- Fairness tests should be documented.
- Significant disparities should be investigated.
- Identified bias issues should have corrective action records.

**Control Priority:** High

---

# R22 – Over-Reliance on AI

**Risk Category:** Governance

**Risk Level:** High

### Control CTL-022 – Responsible AI Usage Framework

**Control Type:** Preventive and Detective

**Control Description:**

The organization should ensure that customers and employees understand the limitations of AI-generated responses and do not rely on AI without appropriate verification in sensitive situations.

**Implementation Approach:**

1. Communicate AI limitations.
2. Provide human support options.
3. Train employees on responsible AI usage.
4. Require human verification for sensitive decisions.
5. Monitor inappropriate reliance patterns.

**Responsible Owner:** Customer Support Manager

**Effectiveness Criteria:**

- Employee training completion should be monitored.
- Human escalation options should be accessible.
- Sensitive workflows should be reviewed for appropriate human involvement.

**Control Priority:** High

---

# R23 – Lack of Transparency

**Risk Category:** Ethical

**Risk Level:** Medium

### Control CTL-023 – AI Transparency and Disclosure

**Control Type:** Preventive

**Control Description:**

The AI customer support system should clearly communicate when customers are interacting with an AI assistant and explain relevant capabilities and limitations.

**Implementation Approach:**

1. Clearly identify AI-powered interactions.
2. Explain the assistant's capabilities and limitations.
3. Provide appropriate information about automated processing.
4. Offer human support alternatives.
5. Maintain transparent AI interaction policies.

**Responsible Owner:** AI Governance Manager

**Effectiveness Criteria:**

- AI disclosure should be visible to customers.
- Transparency requirements should be reviewed.
- Customer feedback regarding AI interactions should be monitored.

**Control Priority:** Medium

---

# R24 – Regulatory Non-Compliance

**Risk Category:** Compliance

**Risk Level:** High

### Control CTL-024 – AI Regulatory Compliance Management

**Control Type:** Preventive and Detective

**Control Description:**

The organization should establish a compliance management framework to identify, evaluate, and monitor applicable legal, regulatory, privacy, and AI governance requirements.

**Implementation Approach:**

1. Identify applicable regulatory obligations.
2. Conduct periodic compliance assessments.
3. Maintain relevant compliance documentation.
4. Review data processing and privacy practices.
5. Monitor regulatory changes.
6. Obtain legal and compliance approval before production deployment where required.

**Responsible Owner:** Compliance Officer

**Effectiveness Criteria:**

- Applicable legal requirements should be documented.
- Compliance assessments should be completed.
- Identified compliance gaps should have assigned corrective actions.
- Relevant documentation should be maintained.

**Control Priority:** High

---

# R25 – Intellectual Property Violation

**Risk Category:** Compliance

**Risk Level:** Medium

### Control CTL-025 – Intellectual Property Protection

**Control Type:** Preventive and Detective

**Control Description:**

The organization should ensure that content used by the AI system and generated for customers does not knowingly violate intellectual property rights or licensing requirements.

**Implementation Approach:**

1. Review licensing rights for knowledge-base materials.
2. Maintain records of approved content sources.
3. Establish intellectual property usage policies.
4. Review potentially infringing outputs.
5. Introduce a process for handling intellectual property complaints.

**Responsible Owner:** Legal and Compliance Manager

**Effectiveness Criteria:**

- Content licensing records should be maintained.
- Approved content sources should be documented.
- Potential intellectual property violations should be investigated.

**Control Priority:** Medium

---

## 4. Consolidated Control Register

The following table summarizes all 25 proposed controls.

| Control ID | Related Risk | Control Name                              | Control Type           | Priority |
| ---------- | ------------ | ----------------------------------------- | ---------------------- | -------- |
| CTL-001    | R01          | Grounded AI Response Validation           | Preventive             | High     |
| CTL-002    | R02          | Knowledge Base Quality Management         | Preventive, Detective  | High     |
| CTL-003    | R03          | Conversational Context Validation         | Preventive             | High     |
| CTL-004    | R04          | AI Response Consistency Testing           | Detective, Preventive  | Medium   |
| CTL-005    | R05          | Sensitive Data Loss Prevention            | Preventive, Detective  | High     |
| CTL-006    | R06          | Personal Data Protection Framework        | Preventive, Detective  | High     |
| CTL-007    | R07          | Data Retention and Deletion Management    | Preventive, Corrective | High     |
| CTL-008    | R08          | Third-Party Data Protection Assessment    | Preventive, Detective  | High     |
| CTL-009    | R09          | AI Prompt Injection Protection Framework  | All Three              | Critical |
| CTL-010    | R10          | Identity and Access Management            | Preventive, Detective  | High     |
| CTL-011    | R11          | Secure API Management                     | Preventive, Detective  | High     |
| CTL-012    | R12          | Account Security and Compromise Detection | All Three              | High     |
| CTL-013    | R13          | Secure Document Ingestion                 | Preventive, Detective  | High     |
| CTL-014    | R14          | System Availability and Disaster Recovery | All Three              | High     |
| CTL-015    | R15          | Third-Party Service Resilience            | All Three              | High     |
| CTL-016    | R16          | AI Performance Monitoring                 | Preventive, Detective  | Medium   |
| CTL-017    | R17          | Integration Reliability Management        | All Three              | High     |
| CTL-018    | R18          | Human-in-the-Loop Governance              | Preventive, Corrective | High     |
| CTL-019    | R19          | AI Accountability Framework               | Preventive             | Medium   |
| CTL-020    | R20          | Centralized Audit Logging and Monitoring  | Detective              | High     |
| CTL-021    | R21          | AI Fairness and Bias Evaluation           | Preventive, Detective  | High     |
| CTL-022    | R22          | Responsible AI Usage Framework            | Preventive, Detective  | High     |
| CTL-023    | R23          | AI Transparency and Disclosure            | Preventive             | Medium   |
| CTL-024    | R24          | AI Regulatory Compliance Management       | Preventive, Detective  | High     |
| CTL-025    | R25          | Intellectual Property Protection          | Preventive, Detective  | Medium   |

---

## 5. Control Implementation Prioritization

Controls should be implemented according to the severity of their associated risks.

### Priority 1 – Immediate Implementation Planning

These controls address the highest-priority security and privacy concerns.

- CTL-009 – Prompt Injection Protection.
- CTL-005 – Sensitive Data Loss Prevention.
- CTL-006 – Personal Data Protection.
- CTL-008 – Third-Party Data Protection.
- CTL-010 – Identity and Access Management.

### Priority 2 – High-Priority Implementation

These controls address significant AI, cybersecurity, operational, and governance risks.

- CTL-001 – Grounded AI Response Validation.
- CTL-002 – Knowledge Base Quality Management.
- CTL-003 – Conversational Context Validation.
- CTL-007 – Data Retention Management.
- CTL-011 – Secure API Management.
- CTL-012 – Account Security.
- CTL-013 – Secure Document Ingestion.
- CTL-014 – System Availability.
- CTL-015 – Third-Party Service Resilience.
- CTL-017 – Integration Reliability.
- CTL-018 – Human-in-the-Loop Governance.
- CTL-020 – Audit Logging.
- CTL-021 – Fairness Evaluation.
- CTL-022 – Responsible AI Usage.
- CTL-024 – Regulatory Compliance.

### Priority 3 – Planned Implementation

These controls address Medium risks and should be incorporated into the ongoing governance and improvement process.

- CTL-004 – Response Consistency Testing.
- CTL-016 – Performance Monitoring.
- CTL-019 – Accountability Framework.
- CTL-023 – AI Transparency.
- CTL-025 – Intellectual Property Protection.

**Note:** These are proposed planning priorities. The actual implementation sequence should also consider dependencies, legal obligations, business impact, and available resources.

---

## 6. Control Effectiveness Evaluation

A control should not be considered effective simply because it has been documented or planned.

Its implementation and actual performance must be evaluated.

We will use the following evaluation framework:

| Evaluation Status        | Meaning                                                      |
| ------------------------ | ------------------------------------------------------------ |
| Not Implemented          | Control has not yet been deployed.                           |
| Implemented – Not Tested | Control exists but has not been adequately evaluated.        |
| Partially Effective      | Control is implemented but has identified weaknesses.        |
| Effective                | Control has passed its defined effectiveness tests.          |
| Requires Improvement     | Control needs additional improvements or corrective actions. |

For this project, all controls are currently classified as **Proposed – Not Implemented**.

Their effectiveness will be determined only after appropriate testing and evidence collection.

---

## 7. Assumptions and Limitations

1. The Nexlevr deployment is a fictional scenario used for this risk management exercise.
2. All controls represent proposed recommendations.
3. No control has been confirmed as implemented by Nexlevr.
4. Risk owners represent proposed organizational roles.
5. Effectiveness criteria are preliminary and should be converted into approved measurable targets during implementation planning.
6. The proposed controls may require modification based on the actual AI architecture, vendor capabilities, business requirements, and applicable laws.
7. Risk scores from Step 5 represent inherent risks and will not automatically change merely because controls have been proposed.

---

## 8. Conclusion

This step establishes a detailed control development framework for all 25 identified AI-related risks.

A total of 25 proposed controls have been developed, with each control linked to its corresponding risk.

The framework includes preventive, detective, and corrective measures covering AI performance, data privacy, cybersecurity, operations, governance, ethics, and compliance.

The highest implementation priority is assigned to Prompt Injection Protection because R09 represents the only Critical inherent risk in the assessment.

The proposed controls will provide the foundation for evaluating control implementation, effectiveness, and residual risk.

