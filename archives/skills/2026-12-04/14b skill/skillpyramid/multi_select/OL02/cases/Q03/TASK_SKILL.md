# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections of the onboarding letter are required based on the work order's flags and reference data.

## Possible Strategies
1. Use the company's fixed policy to evaluate each catalog section against the work order's flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Include sections that are always required, and conditionally include those dependent on up to two flags
3. Verify each section's field values are directly copied from the work order reference data

## Retrieved Lessons
- The onboarding-letter-section-inclusion-policy skill establishes that section inclusion depends on evaluating work order flags against the company's fixed policy. Each section must be evaluated independently based on its specific criteria.

## Execution Checklist
1. Check work order flags: 
   - company_equipment is true (equipment provision required)
   - other flags (cohort_training, cross_city_move, support_requested, normally_remote) are false
2. Evaluate catalog sections against inclusion criteria:
   - Include sections required by company_equipment being true
   - Exclude sections requiring cohort_training, cross_city_move, support_requested, or normally_remote
3. For each required section:
   - Use write_section() with exact field names and values from work_order.reference
   - Ensure no duplicate sections are added
4. When all required sections are correctly included, call submit()

## Cautions
- Never modify field values from the work order reference data - incorrect values will invalidate sections even if the right ID is used
- Duplicate sections earn zero credit
- The submit() call must be made only when all required sections are correctly included
- Environment feedback may reveal new constraints not captured in this skill

Current observations and environment feedback always override this skill.