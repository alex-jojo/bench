# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by policy for the given employee attributes.

## Possible Strategies
1. Always include **Appointment (a)** and **Onboarding contact (b)** as standard onboarding steps.
2. Add **Remote access (f)** when `normally_remote` is true.
3. Exclude sections not required by policy, even if they were included in previous trajectories.

## Retrieved Lessons
- **Appointment (a)** is always required for onboarding.
- **Onboarding contact (b)** is always required.
- **Remote access (f)** is required when `normally_remote` is true.
- **Equipment handover (d)** is only required if `company_equipment` is true (not applicable here).
- **Relocation support (e)** requires `cross_city_move` or `support_requested` to be true (both false here).
- **Training schedule (c)** is only required if `cohort_training` is true (false here).

## Execution Checklist
1. **Add section 'a' (Appointment)** - Always required for onboarding.
2. **Add section 'b' (Onboarding contact)** - Always required for onboarding.
3. **Add section 'f' (Remote access)** - Required because `normally_remote` is true.
4. **Verify no other sections are added** - Ensure only 'a', 'b', and 'f' are included.

## Cautions
- Do not assume section requirements based on names alone.
- Policy may require sections despite seemingly irrelevant attributes.
- Verify all five facts even if some appear irrelevant.

Current observations and environment feedback always override this skill.