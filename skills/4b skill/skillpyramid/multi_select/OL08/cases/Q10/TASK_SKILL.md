# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify and generate required onboarding letter sections based on employee attributes and work order flags, ensuring all fields are correctly populated.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, cross_city_move, support_requested)
2. Check work order flags (company_equipment, normally_remote)
3. Map attributes to required sections using company policy
4. Generate sections with correct field values

## Retrieved Lessons
- Cross-city move triggers relocation section (multi-select-ol08-r01)
- Support requested requires relocation details (multi-select-ol08-r09)
- Cohort training requires training section (multi-select-ol08-r14)
- Work order flags determine equipment and remote status (multi-select-ol08-r18)

## Execution Checklist
1. Check if `cohort_training` is true → include section `c` (training_session, training_date)
2. Check if `cross_city_move` is true → include section `e` (relocation_contact, relocation_deadline)
3. Check if `normally_remote` is true → include section `f` (access_slot)
4. Check if `company_equipment` is true → include section `d` (handover_method, handover_date)
5. Check if `support_requested` is true → include section `e` (relocation_contact, relocation_deadline)
6. Verify all fields match the reference data
7. Call `submit()` when all required sections are correctly included

## Cautions
- Ensure no duplicate sections
- Verify field values match work order data
- Avoid including sections not required by policy
- Current observations and environment feedback always override this skill