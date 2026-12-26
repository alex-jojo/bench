# Onboarding Letter Section Evaluation for Remote Employee

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete onboarding letter for employees who usually work remotely by evaluating work order flags against predefined inclusion rules.

## Possible Strategies
1. Use flag evaluation logic to determine required sections
2. Map reference data fields to appropriate sections
3. Append sections to draft using write_section
4. Submit when all required sections are correctly included

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion**: Provides flag evaluation logic for section inclusion. Always include sections a (position/start date) and b (contact info). Section f (access slot) is required when normally_remote is true.
- **multi-select-ol08-r08**: Confirms that sections must be determined strictly by policy rules and flag states. No duplicate sections allowed in final draft.
- **multi-select-ol08-r17**: Validates that field values must be directly copied from work_order.reference, not assumed.

## Execution Checklist
1. Verify work_order.flags contains all required attributes (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
2. Confirm normally_remote is true → include section f (access slot)
3. Always include sections a (position/start date) and b (contact info)
4. Map fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section f: access_slot
5. Call write_section for each required section with exact field values from reference data
6. Submit when draft contains exactly one copy of every required section with accurate fields

## Cautions
- Must ensure field values are directly copied from work_order.reference, not assumed
- Duplicate sections or incorrect field values result in failure
- Section order is irrelevant but completeness is mandatory
- Always validate against work_order.reference to avoid missing required fields

Current observations and environment feedback always override this skill.