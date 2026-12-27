# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections based on employee attributes like remote work status, cohort training, and company equipment.

## Possible Strategies
1. Check the `normally_remote` flag to include remote access (f).
2. Evaluate `cohort_training` to determine if training schedule (c) is needed.
3. Verify `company_equipment` to decide on equipment handover (d).
4. Assess `cross_city_move` and `support_requested` for relocation support (e).

## Retrieved Lessons
- **onboarding-requirements**: Maps employee facts to specific sections (a, c, d, f).
- **multi-select-ol01-r03**: Ensures sections are added only when facts explicitly trigger them.

## Execution Checklist
- **Add "a (Appointment)"** if a specific start date is required (e.g., 2027-05-31).
- **Add "c (Training schedule)"** if `cohort_training` is true.
- **Add "d (Equipment handover)"** if `company_equipment` is true.
- **Add "f (Remote access)"** if `normally_remote` is true.
- **Exclude "b (Onboarding contact)"**, "e (Relocation support)", "x (Referral award)", and "y (Anniversary benefit)" unless explicitly required by policy.

## Cautions
- Policy may differ from surface-level expectations; always verify against company-specific rules.
- Do not add sections for untested possibilities (e.g., "b" or "e" if not directly linked to facts).
- Ensure the final draft contains exactly the required sections, no more, no less.