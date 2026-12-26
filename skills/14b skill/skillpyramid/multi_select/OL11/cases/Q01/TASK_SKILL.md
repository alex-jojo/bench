# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the five facts using company policy rules, checking for explicit dependencies between section IDs and employee attributes. Prioritize conditional logic from retrieved skills, and avoid assumptions based on section names.

## Retrieved Lessons
- **onboarding-section-policy-logic**: Provides core logic for mapping employee attributes to section requirements.
- **multi-select-ol11-r01**: Suggests provisional selection workflow for onboarding sections, emphasizing conditional inclusion/exclusion based on facts.
- **multi-select-ol11-r03**: Indicates need for conditional evaluation of section dependencies, noting that `a` (Appointment) and `b` (Onboarding contact) may be universally required.
- **multi-select-ol11-r06**: Highlights importance of policy rule adherence over intuitive assumptions, e.g., excluding `e` when `support_requested = false`.
- **multi-select-ol11-r08**: Confirms `e` is required when `support_requested = true`, but cautions against assuming other sections based on names.

## Execution Checklist
1. **Parse employee attributes** from `work_order.flags`:
   - `cohort_training`: false
   - `company_equipment`: false
   - `cross_city_move`: false
   - `support_requested`: false
   - `normally_remote`: false

2. **Cross-reference each catalog entry** with policy rules:
   - **a (Appointment)**: May be required unconditionally (e.g., based on trajectory R03, where it was rewarded despite no explicit fact).
   - **b (Onboarding contact)**: May be required unconditionally (e.g., based on trajectory R03, where it was rewarded despite no explicit fact).
   - **c (Training schedule)**: Excluded when `cohort_training = false` (per R01).
   - **d (Equipment handover)**: Excluded when `company_equipment = false` (per R01).
   - **e (Relocation support)**: Excluded when `support_requested = false` (per R01 and R06).
   - **f (Remote access)**: Excluded when `normally_remote = false` (per R01).
   - **x (Referral award)** and **y (Anniversary benefit)**: Unrelated to the current facts (no evidence for inclusion).

3. **Apply conditional logic**:
   - Include **a** and **b** if they are universally required (based on trajectory evidence).
   - Exclude all other sections due to false flags.

4. **Submit the draft** containing only the required sections.

## Cautions
- Do not assume section requirements based on name similarity (e.g., "Relocation support" does not automatically trigger section `e`).
- Follow policy rules strictly, even when they contradict intuitive expectations (e.g., `c` is excluded when `cohort_training = false`).
- All decisions must be based on the five defined facts and catalog entries; do not include sections like `x` or `y` unless explicitly justified by the request.

Current observations and environment feedback always override this skill.