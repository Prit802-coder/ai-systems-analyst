# Intermediate Quest 1 - What Could Go Wrong? Chatbot Review

## Quest objective
Assess likely failure modes for a hypothetical SkyBridge Airlines AI-powered customer-support chatbot and recommend practical preventive controls.

## Hypothetical scenario
SkyBridge Airlines is a hypothetical airline. This workbook contains analyst estimates and proposed controls only; it does not represent real SkyBridge business data or measured airline statistics.

The chatbot is intended to support:
- Flight status and gate information
- Booking changes
- Baggage information
- Refund requests
- Check-in assistance
- Special-assistance requests

Its relevant channels are the website, mobile application and WhatsApp. External dependencies include the reservation system, payment gateway, flight operations system, customer database / CRM and human customer-support team.

## Risk methodology
Each scenario uses a qualitative 1–5 impact score and a qualitative 1–5 likelihood score.

- Impact 1 = Negligible; 2 = Low; 3 = Moderate; 4 = High; 5 = Critical
- Likelihood 1 = Rare; 2 = Unlikely; 3 = Possible; 4 = Likely; 5 = Very likely
- Risk Score = Impact Score × Likelihood Score
- Low = 1–4
- Medium = 5–9
- High = 10–16
- Critical = 17–25

The workbook formulas calculate the score and classification. Priority rank is based on descending score. Equal scores receive a consistent tie-break rank by first occurrence in the table, so the same workbook row order determines selection.

## Worksheet guide

### Risk Assessment
Contains all 15 supplied failure scenarios, detailed descriptions, examples, stakeholders, supplied impact and likelihood scores, rationales, calculated risk scores, classifications and priority ranks. It also includes methodology, a color legend and conditional formatting.

### Top 5 Preventive Fixes
Contains the requested five preventive controls in priority order:
1. F02 - Outdated flight status or gate information
2. F04 - Failed human hand-off during disruptions
3. F01 - Fabricated fare or refund policy
4. F05 - Incorrect booking modification or duplicate refund
5. F09 - Incorrect passenger-rights information

Each control includes practical implementation details, ownership, a measurable KPI, a measurement method and the expected outcome.

## Top five summary
- **Priority 1 — F02:** Live-flight feed integration, timestamps and stale-data safeguards.
- **Priority 2 — F04:** Mandatory escalation triggers, queue monitoring and fallback routes.
- **Priority 3 — F01:** Approved, version-controlled policy grounding and escalation.
- **Priority 4 — F05:** Authenticated, deterministic transactions with confirmation and idempotency.
- **Priority 5 — F09:** Route- and jurisdiction-specific approved guidance with human escalation.

## Assumptions and limitations
- The scenario is hypothetical and should be validated through internal workshops before operational use.
- Scores are qualitative initial estimates, not measurements or evidence from production.
- KPI targets and thresholds are not specified because no baseline or operating target data is provided.
- The controls are intended as design recommendations; legal, privacy, accessibility and safety requirements may require additional review.
- A live implementation should include security testing, policy owner approval, channel consistency testing and human-oversight procedures.

## Opening the workbook
Open `SkyBridge-AI-Chatbot-Risk-Assessment.xlsx` in Microsoft Excel or LibreOffice Calc. The risk formulas recalculate automatically when the workbook opens. Use the filters on the table headers and freeze panes to inspect the assessment.
