# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for new hires based on employee facts and company policy using a rule-based engine.

## Possible Strategies
Use rule engine to evaluate each catalog entry against employee facts, checking for mandatory sections based on cohort training, equipment issuance, and relocation status.

## Retrieved Lessons
- **multi-select-ol03-r03**: Rule engine for equipment and cohort training cases
- **multi-select-ol03-r04**: Cross-city relocation with support request handling
- **multi-select-ol03-r07**: Provisional rule-based selection logic with explicit section requirements

## Execution Checklist
1. Confirm employee facts: 
   - `cohort_training = true`
   - `company_equipment = true`
   - `cross_city_move = false`
   - `support_requested = false`
   - `normally_remote = false`

2. Apply rule-based logic:
   - **Section b (Onboarding contact)** is always required
   - **Section d (Equipment handover)** is required when `company_equipment = true`
   - **Section c (Training schedule)** is required when `cohort_training = true`
   - **Sections a, e, f, x, y** are not required based on current facts

3. Add sections to draft using `add_section()`:
   - First add **b** (Onboarding contact)
   - Then add **d** (Equipment handover)
   - Then add **c** (Training schedule)

4. Submit final draft using `submit()` when all required sections are added

## Cautions
- Do not assume section requirements based solely on name matches (e.g., "relocation" in section e)
- Only include sections explicitly mandated by policy rules
- Verify against all five defined employee facts before adding any section
- Never include sections x (Referral award) or y (Anniversary benefit) unless explicitly required by policy

Current observations and environment feedback always override this skill.