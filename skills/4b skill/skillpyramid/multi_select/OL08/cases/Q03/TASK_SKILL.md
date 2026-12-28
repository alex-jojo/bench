# Onboarding Sections Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
1. **Check each catalog entry against the provided facts and policy guidelines.**
2. **Verify applicability based on the five facts and catalog rules.**
3. **Prioritize sections that directly align with the given facts (e.g., company_equipment = true).**

## Retrieved Lessons
- **Equipment handover (d):** Required when company_equipment is true. 
- **Relocation support (e):** Only required if support_requested is true. 
- **Training schedule (c):** Only required if cohort_training is true. 
- **Appointment (a) and Onboarding contact (b):** Not explicitly required by the facts, but may be implied by the onboarding process.

## Execution Checklist
- **company_equipment = true:** Add section `d` (Equipment handover).
- **support_requested = false:** Do not add section `e` (Relocation support).
- **cohort_training = false:** Do not add section `c` (Training schedule).
- **cross_city_move = false:** No relocation-related sections required.
- **normally_remote = false:** Do not add section `f` (Remote access).
- **Appointment (a) and Onboarding contact (b):** Not required by the facts, so they are excluded.

## Cautions
- Policy guidelines may differ from intuitive expectations; always verify against provided facts and catalog rules.
- Sections like `a` and `b` may be implied by the onboarding process but are not strictly required by the facts.
- Only add sections that directly align with the given facts and catalog rules.