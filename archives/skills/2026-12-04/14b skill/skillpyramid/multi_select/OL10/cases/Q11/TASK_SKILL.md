# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate work order flags to determine which sections must be included in onboarding letters, which are conditionally required, and which must be excluded to avoid duplicates

## Possible Strategies
1. Always include mandatory sections a (position/start date) and b (contact details)
2. Conditionally include sections based on flags:
   - Section c (training details) if cohort_training = true
   - Section d (handover method/date) if company_equipment = true
   - Section e (relocation details) if cross_city_move = true (may require support_requested = true in some cases)
   - Section f (access slot) if normally_remote = true
3. Exclude sections not triggered by any flag or reference data fields
4. Verify that each section is written exactly once (no duplicates)

## Retrieved Lessons
- **conditional-onboarding-section-inclusion**: Provides framework for evaluating section inclusion based on work order flags
- **multi-select-ol10-r08**: Contains provisional rules for section inclusion based on cross-city move, company equipment, and remote status
- **multi-select-ol10-r01**: Defines relocation section inclusion based on cross-city move flag

## Execution Checklist
1. Parse work order flags for conditional attributes (cross_city_move, company_equipment, support_requested, cohort_training, normally_remote)
2. Apply inclusion rules:
   - Always include sections a and b
   - Include section d if company_equipment = true
   - Include section e if cross_city_move = true (note: some rules require support_requested = true, but this is untested in current context)
   - Include section f if normally_remote = true
3. Write required sections with correct field values:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section d: handover_method, handover_date
   - Section e: relocation_contact, relocation_deadline
   - Section f: access_slot
4. Submit when all required sections are correctly included

## Cautions
- Must ensure field values are copied directly from work_order reference, not assumed
- Duplicate sections or incorrect field values will fail the task
- Section inclusion depends on exact flag combinations (e.g., section e may require both cross_city_move and support_requested in some cases)
- Current observation shows support_requested = false, but cross_city_move = true - this may trigger section e based on conflicting rules (some provisional skills suggest cross_city_move alone is sufficient, others require both flags)

Current observations and environment feedback always override this skill.