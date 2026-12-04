# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy-implementation: Determine required sections in an onboarding letter based on employee attributes and company policy.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required.
2. Include section d (handover method/date) when `company_equipment` is true.
3. Include section f (access slot) when `training_date` is specified in reference data.
4. Exclude relocation sections (e.g., e) when `support_requested` is false, even if `cross_city_move` is true.
5. Verify all required fields for each section are present in the work order reference data.

## Retrieved Lessons
- From multi-select-ol05-r06: Sections a, b, d, and f are required based on flag values and reference data fields.
- From multi-select-ol05-r08: Sections are included based on presence of required fields in reference data, not directly on flags.
- From multi-select-ol05-r13: Section y (benefit name) is excluded when no explicit attribute triggers it.

## Execution Checklist
1. Write section a with `position` and `start_date` from reference data.
2. Write section b with `contact_name` and `contact_email` from reference data.
3. If `company_equipment` is true, write section d with `handover_method` and `handover_date`.
4. If `training_date` is present in reference data, write section f with `access_slot`.
5. Exclude any sections related to relocation support when `support_requested` is false.
6. Ensure no duplicate sections are written.
7. Submit when all required sections are correctly included.

## Cautions
- Must strictly follow the company's section inclusion policy based on employee attributes.
- Each section must be written exactly once with all required fields.
- Incorrect field values invalidate entire sections.
- Duplicate sections earn zero credit.
- Final submission must occur after all required sections are correctly included.

Current observations and environment feedback always override this skill.