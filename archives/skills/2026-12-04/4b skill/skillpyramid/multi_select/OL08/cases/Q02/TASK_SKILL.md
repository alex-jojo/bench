# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are included with correct field values.

## Possible Strategies
1. Evaluate each catalog section's requirements against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and work order flags.
2. Map each catalog section to applicable attributes using policy rules.
3. Verify section inclusion based on policy rules and reference data.

## Retrieved Lessons
- Use `cohort_training` flag to determine training section inclusion (section `c`).
- Always include section `a` (position, start date) and section `b` (contact info).
- Include section `c` (training session, training date) when `cohort_training` is true.
- Exclude section `d` (handover) when `company_equipment` is false.
- Exclude section `e` (relocation) when `cross_city_move` is false and `support_requested` is false.
- Exclude section `f` (access slot) when `normally_remote` is false.
- Section `x` (referral code) is not required in this case.

## Execution Checklist
1. Check `cohort_training` flag: true → include section `c`.
2. Always include section `a` (position: "Office Coordinator", start_date: "2027-01-18").
3. Always include section `b` (contact_name: "Casey Moss", contact_email: "casey.moss@example.org").
4. Include section `c` (training_session: "TR-9687", training_date: "2027-01-20").
5. Verify all fields match reference data exactly.

## Cautions
- Current observation overrides policy rules.
- Ensure all field values match reference data exactly.
- Do not include unrequired sections (e.g., `d`, `e`, `f`, `x`).
- Submit only after all required sections are correctly included.