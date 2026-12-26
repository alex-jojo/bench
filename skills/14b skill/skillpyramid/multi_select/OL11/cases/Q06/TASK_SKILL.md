# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the five facts using the company's fixed policy, checking if sections always apply, never apply, or depend on specific facts. Follow the policy rules strictly without assuming section relevance based on names.

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides the core logic for evaluating sections against policy rules.
- **multi-select-ol11-r01**: Confirms that "Remote access" (f) is required when `normally_remote` is true.
- **multi-select-ol11-r02**: Emphasizes that sections must be determined by facts, not names, and explicitly excludes sections like "Relocation support" (e) when `support_requested` is false.
- **multi-select-ol11-r03**: Highlights that "Training schedule" (c) is required when `cohort_training` is true but not in this case.
- **multi-select-ol11-r08**: Warns against assuming sections like "Appointment" (a) or "Referral award" (x) are required unless explicitly tied to facts.

## Execution Checklist
1. **Parse the employee's profile facts**:
   - `normally_remote`: true
   - `cohort_training`: false
   - `company_equipment`: false
   - `cross_city_move`: false
   - `support_requested`: false

2. **Evaluate each catalog section against the policy rules**:
   - **Section f ("Remote access")**: Required when `normally_remote` is true.
   - **Section e ("Relocation support")**: Excluded because `support_requested` is false.
   - **Section c ("Training schedule")**: Excluded because `cohort_training` is false.
   - **Section d ("Equipment handover")**: Excluded because `company_equipment` is false.
   - **Sections a, b, x, y**: No facts justify their inclusion; avoid assuming they are required based on names.

3. **Select sections that match the policy criteria**:
   - Add **f** ("Remote access") to the draft.

4. **Add selected sections to the draft using `add_section`**:
   - Use `add_section("f")` to include "Remote access".

5. **Submit the completed draft**:
   - After adding all required sections, use `submit()`.

## Cautions
- Do not assume sections are required based on name matching alone.
- Ensure no duplicate sections are added to the draft.
- Verify all selections against the company's fixed policy.
- Avoid adding sections like "Referral award" (x) or "Anniversary benefit" (y) unless explicitly justified by the facts.

Current observations and environment feedback always override this skill.