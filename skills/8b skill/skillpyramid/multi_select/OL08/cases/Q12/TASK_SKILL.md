# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy, ensuring all necessary sections are included without duplicates.

## Possible Strategies
1. Analyze the five facts in the work order
2. Match each fact to the applicable section requirements
3. Add sections based on policy rules and fact values
4. Verify no unneeded sections are included

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true (direct policy link)
- **Equipment handover (d)** is required when `company_equipment` is true (confirmed by policy)
- **Training schedule (c)** is required when `cohort_training` is true (explicit fact match)
- **Remote access (f)** is required when `normally_remote` is true (policy dependency)
- **Onboarding contact (b)** is required for cross-city moves (`cross_city_move` = true)
- **Appointment (a)** is universally required for onboarding (policy mandate)

## Execution Checklist
1. **Add 'e' (Relocation support)** - Required due to `support_requested` = true and `cross_city_move` = true
2. **Add 'd' (Equipment handover)** - Required due to `company_equipment` = true
3. **Add 'c' (Training schedule)** - Required due to `cohort_training` = true
4. **Add 'f' (Remote access)** - Required due to `normally_remote` = true
5. **Add 'b' (Onboarding contact)** - Required for cross-city moves
6. **Add 'a' (Appointment)** - Universally required for onboarding

## Cautions
- Avoid adding sections not directly linked to policy rules (e.g., 'x', 'y')
- Verify policy dependencies before adding sections
- Ensure no duplicate sections are added
- Confirm all required sections are included based on fact values

Current observations and environment feedback always override this skill.