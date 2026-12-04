# Evaluate Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task to determine required onboarding letter sections based on work order flags and predefined inclusion policies.

## Possible Strategies
1. Use flag-to-section mapping rules from `evaluate-flags-for-section-inclusion` to identify required sections
2. Populate each required section with fields from work_order.reference
3. Ensure no duplicate sections are added
4. Submit draft when all required sections are correctly included

## Retrieved Lessons
- **evaluate-flags-for-section-inclusion**: Provides core logic for flag-to-section mapping, including always-required sections (a, b) and conditional inclusions based on flags
- **multi-select-ol08-r18**: Confirms section d is required when handover_method/date are present, and section f is required when access_slot is present
- **multi-select-ol08-r11**: Validates that section e is required when support_requested is true, regardless of cross_city_move status

## Execution Checklist
1. Confirm always-required sections a (position/start date) and b (contact info) are included
2. Evaluate flags:
   - cohort_training = true → include section c (training details)
   - company_equipment = true → include section d (handover method/date)
   - support_requested = true → include section e (relocation contact/deadline)
   - normally_remote = true → include section f (access slot)
3. Write each section using `write_section()` with fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
   - Section c: training_session, training_date
   - Section d: handover_method, handover_date
   - Section e: relocation_contact, relocation_deadline
   - Section f: access_slot
4. Call `submit()` when all required sections are correctly included with no duplicates

## Cautions
- Field values must exactly match reference data (e.g., "courier delivery" not "courier")
- Duplicate sections earn zero credit
- Section inclusion depends on flag states and predefined policies, not arbitrary assumptions
- Always verify that `submit()` is called only after all required sections are correctly appended

Current observations and environment feedback always override this skill.