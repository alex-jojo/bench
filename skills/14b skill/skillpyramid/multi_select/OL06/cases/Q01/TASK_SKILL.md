# Onboarding Letter Section Planner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by selecting required sections based on work order flags and reference data fields, ensuring compliance with company policy.

## Possible Strategies
1. **Always include sections a (position/start date) and b (contact info)** based on multi-select-ol06-r20 and onboarding-section-inclusion-policy.
2. **Conditionally include section f (access slot)** when `normally_remote` is false (per multi-select-ol06-r20).
3. **Exclude all other sections** since all flags are false and no conditional requirements are met.

## Retrieved Lessons
- **onboarding-section-inclusion-policy**: Confirms sections a and b are always required, and section f is conditionally required based on `normally_remote`.
- **multi-select-ol06-r20**: Validates that sections a and b are mandatory, and section f is included when `normally_remote` is false.

## Execution Checklist
1. **Verify work order flags**: Confirm all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are false.
2. **Include section a**: Use position and start_date from reference.
3. **Include section b**: Use contact_name and contact_email from reference.
4. **Include section f**: Use access_slot from reference since `normally_remote` is false.
5. **Exclude all other sections**: No conditions are met for sections c, d, e, g, or x.
6. **Write sections in sequence**: Use write_section for each required section with correct fields.
7. **Submit final draft**: Ensure exactly three sections (a, b, f) are included with no duplicates.

## Cautions
- **Avoid adding sections not required by policy** (e.g., d, e, x) as they will result in zero credit.
- **Ensure all fields are correctly populated** from the work order's reference data.
- **Never include duplicate sections** as this invalidates the letter.

Current observations and environment feedback always override this skill.