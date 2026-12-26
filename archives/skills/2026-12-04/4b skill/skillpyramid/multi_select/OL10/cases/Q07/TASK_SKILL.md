# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven section inclusion and field validation for onboarding letters based on employee attributes and work order flags.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Include sections where criteria are met (e.g., handover section for cross_city_move = true).
3. Populate required sections with reference data values.
4. Submit letter when all required sections are correctly included.

## Retrieved Lessons
- Always include section a (Position/Start Date) and section b (Contact Info).
- Include section d (Handover) for cross_city_move = true.
- Include section e (Relocation) for cross_city_move = true.
- Exclude sections c (Training), f (Access Slot), and g (Benefits) as their criteria are not met.

## Execution Checklist
- Check that cross_city_move = true requires section d and e.
- Verify section a and b are always included.
- Confirm no sections are added for cohort_training = false, support_requested = false, or normally_remote = false.
- Use reference data for position, start_date, contact_name, contact_email, handover_method, handover_date, relocation_contact, and relocation_deadline.
- Call submit() after all required sections are correctly included.

## Cautions
- Do not include sections for flags that are false (e.g., cohort_training = false).
- Ensure field values match reference data exactly.
- Avoid duplicates by following flag-driven inclusion rules.
- Current observations and environment feedback always override this skill.