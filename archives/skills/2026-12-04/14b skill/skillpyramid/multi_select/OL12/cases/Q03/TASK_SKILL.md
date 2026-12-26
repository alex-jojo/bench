# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Onboarding Letter Preparation with conditional section inclusion based on employee attributes and company policy

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required
2. Include section d (handover details) when company_equipment is true
3. Include section f (access slot) when company_equipment is true (contrary to some conflicting rules)
4. Exclude relocation sections (e) when support_requested is false
5. Validate all field values directly from work_order.reference

## Retrieved Lessons
- From multi-select-ol12-r05: Sections a and b are always required, and section f is included when access_slot is present
- From multi-select-ol12-r11: Section d is included when company_equipment is true
- From multi-select-ol12-r12: Section f is required when company_equipment is true, even if normally_remote is false
- From multi-select-ol12-r18: Sections a, b, and f are unconditionally included when their fields are present

## Execution Checklist
1. Write section a with fields: position (from work_order.reference.position), start_date (from work_order.reference.start_date)
2. Write section b with fields: contact_name (from work_order.reference.contact_name), contact_email (from work_order.reference.contact_email)
3. Write section d with fields: handover_method (from work_order.reference.handover_method), handover_date (from work_order.reference.handover_date)
4. Write section f with field: access_slot (from work_order.reference.access_slot)
5. Confirm no other sections are required based on current flags (company_equipment: true, support_requested: false, cross_city_move: false, cohort_training: false, normally_remote: false)
6. Submit the draft when all required sections are correctly included

## Cautions
- Strictly follow company policy rules for section inclusion
- Avoid duplicate sections
- Ensure all field values are directly copied from work_order.reference without modification
- Verify that company_equipment: true triggers sections d and f despite conflicting rules about normally_remote
- Do not include relocation sections (e) when support_requested is false

Current observations and environment feedback always override this skill.