# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and validate the required sections for an onboarding letter based on employee attributes and work order data, ensuring compliance with company policy.

## Possible Strategies
1. **Evaluate cross_city_move and support_requested attributes** to determine required sections.
2. **Identify required sections** based on policy and reference data.
3. **Validate section fields** against work order data.
4. **Ensure correct section inclusion and ordering**.

## Retrieved Lessons
- **Cross-city move triggers relocation section (e)**: Required when `cross_city_move` is true.
- **Support requested requires referral_code (x)**: Required when `support_requested` is true.
- **Attribute-based section inclusion**: Sections are determined by attributes like `cross_city_move`, `support_requested`, and `normally_remote`.
- **Section validation against reference data**: Fields must match reference data exactly.

## Execution Checklist
1. **Check cross_city_move**: True → include section `e` (relocation_contact, relocation_deadline).
2. **Check support_requested**: True → include section `x` (referral_code).
3. **Check handover_method and handover_date**: Required for cross-city moves → include section `d`.
4. **Check position and start_date**: Always required → include section `a`.
5. **Check contact information**: Always required → include section `b`.
6. **Validate field values** against reference data (e.g., access_slot, training_session).
7. **Submit** when all required sections are correctly included with valid fields.

## Cautions
- Ensure field values match reference data exactly.
- Avoid duplicate sections.
- Verify section inclusion based on company policy.
- If `normally_remote` is false, section `f` (access_slot) is not required.
- If `cohort_training` is false, section `c` (training_session, training_date) is not required.
- Current observations and environment feedback always override this skill.