# AI-Assisted Customer Review Response System

## Project overview

Quest 2 maps how a hypothetical airline can use AI to assist with customer-review responses while retaining meaningful human review and approval. **SkyBridge Airlines is fictional.** This is an illustrative workflow, not a claim that the system is deployed or a statement of any real airline policy.

## Business scenario and scope

Reviews arrive through customer channels and are stored. AI classifies sentiment, review category and urgency/risk, then drafts a suggested response. The workflow covers review intake through publication and feedback monitoring. AI does not independently approve or publish responses. Serious safety, legal, discrimination or sensitive-passenger complaints are directed to a qualified human support specialist.

## Workflow explanation

1. A customer submits a review.
2. The system receives and stores the review.
3. AI analyzes sentiment (positive, negative or neutral).
4. AI categorizes the review (for example baggage, delay, refund, cancellation or staff behaviour).
5. AI identifies urgency and potential risk.
6. A high-risk decision routes serious complaints to a qualified human support specialist, who reviews the complaint and provides guidance. AI uses that guidance to generate a suggested response; other reviews proceed directly to AI-generated responses.
7. A human reviews the suggested response for accuracy and tone.
8. A human gives final approval, rejects or requests changes. Approved responses proceed to publication; rejected drafts return for AI revision and another human review.
9. Approved responses are published.
10. Customer feedback is monitored.

## Human checkpoints and reasons

- **Checkpoint 1 — Accuracy verification:** Verify flight details, prices, refund policies and compensation claims against approved information. AI may generate incorrect or fabricated information.
- **Checkpoint 2 — Tone and empathy review:** Check that the response is polite, respectful and empathetic. AI may generate insensitive or inappropriate wording.
- **Checkpoint 3 — Final approval:** A human approves before publication. Rejected or changed drafts return for AI revision and human re-review. This prevents incorrect or harmful responses from reaching customers.
- **Checkpoint 4 — High-risk complaint escalation:** Safety, legal, discrimination or sensitive passenger situations go to a qualified human support team. These cases require human judgment and accountability.

## AI responsibilities versus human responsibilities

AI analyzes sentiment, categorizes reviews, flags urgency/risk and proposes response wording. Humans verify facts and policy, assess empathy and context, handle high-risk cases, and make the final publication decision. The system must not allow the AI to publish on its own.

## Tools used

- Draw.io / diagrams.net native editable shapes and connectors (`.drawio`).
- Python and ReportLab to generate the matching vector PDF.

## Key learning outcomes

- Human checkpoints should be placed where errors can create customer, legal or reputational harm.
- AI output is a suggestion, not an authoritative source of policy or flight facts.
- Risk-based escalation, repeatable review criteria and explicit human approval help preserve accountability.
- Feedback monitoring closes the workflow after publication.
