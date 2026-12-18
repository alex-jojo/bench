# Onboarding Section Selection Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policy, ensuring compliance with fact-based rules.

## Possible Strategies
1. **Always Required**: Add "a" (Appointment) as a standard onboarding step.
2. **Cohort Training**: Add "c" (Training schedule) when `cohort_training` is true.
3. **Remote Work**: Add "f" (Remote access) when `normally_remote` is true.
4. **Conditional Requirements**: Verify other sections against explicit facts without assumptions.

## Retrieved Lessons
- **Appointment (a)**: Always required for onboarding (confirmed by policy alignment).
- **Training Schedule (c)**: Required when `cohort_training` is true (direct fact match).
- **Remote Access (f)**: Required when `normally_remote` is true (direct fact match).
- **Equipment Handover (d)**: Not required when `company_equipment` is false.
- **Relocation Support (e)**: Not required when `support_requested` and `cross_city_move` are false.

## Execution Checklist
1. **Add "a" (Appointment)**: Always required.  
2. **Add "c" (Training schedule)**: `cohort_training` is true.  
3. **Add "f" (Remote access)**: `normally_remote` is true.  
4. **Verify No Other Sections**: Ensure no unverified sections (e.g., d, e, x, y) are added.  

## Cautions
- Avoid adding sections without explicit policy linkage to facts.  
- Do not assume requirements based on section names; strictly follow fact-based rules.  
- Ensure no duplicates or omissions in the final draft.

Current observations and environment feedback always override this skill.