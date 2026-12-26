# Onboarding Letter Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate work order flags to determine required onboarding letter sections (a, b, c, d) and populate them with correct field values from reference data.

## Possible Strategies
1. Use flag evaluation rules to identify required sections
2. Write each required section with exact field values from work_order.reference
3. Submit when all required sections are correctly included

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion**: Provides core logic for determining section inclusion based on flags. Always includes sections a (position/start date) and b (contact info). Includes section c (training details) if `cohort_training` is true, and section d (equipment issuance) if `company_equipment` is true.
- **multi-select-ol08-r14**: Demonstrates how `company_equipment` flag affects section inclusion, showing that equipment-related sections are included when true.

## Execution Checklist
1. Confirm work_order.flags contains all required attributes (cohort_training, company_equipment, etc.)
2. Evaluate flags to determine required sections:
   - Always include sections a and b
   - Include section c if `cohort_training` is true
   - Include section d if `company_equipment` is true
3. Write each required section with fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section d: handover_method, handover_date
4. Verify no duplicate sections are added
5. Call submit when all required sections are correctly included

## Cautions
- Must copy field values directly from work_order.reference, not assume values
- Duplicate sections or incorrect field values will fail the task
- Section inclusion rules may depend on flag combinations not explicitly stated in the context
- Verify that `handover_method` and `handover_date` are present in reference data before including section d

Current observations and environment feedback always override this skill.