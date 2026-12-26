# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes and validate field accuracy against reference data.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Write required sections with exact field values from reference data
3. Submit the letter only when all required sections are correctly included

## Retrieved Lessons
- **Section a (Position & Start Date)**: Always required. Use reference fields: position, start_date
- **Section b (Contact Name & Email)**: Always required. Use reference fields: contact_name, contact_email
- **Section c (Training Session & Date)**: Required if cohort_training is true. Use reference fields: training_session, training_date
- **Section d (Handover Method & Date)**: Required if company_equipment is true. Use reference fields: handover_method, handover_date
- **Section e (Relocation Contact & Deadline)**: Required if support_requested is true. Use reference fields: relocation_contact, relocation_deadline
- **Section f (Access Slot)**: Required if normally_remote is true. Use reference field: access_slot

## Execution Checklist
- Verify all required sections are included exactly once
- Confirm field values match reference data exactly (e.g., dates, names)
- Ensure no sections are added based on more than two attributes
- Validate that conditional sections align with attribute values (e.g., section e only if support_requested is true)
- Submit only when all required sections have correct fields

## Cautions
- Fields must match reference data exactly or the letter fails
- Duplicate sections invalidate the entire letter
- Some sections may depend on multiple attributes (e.g., section e could also require cross_city_move)
- Always check attribute values against policy conditions before including sections

Current observations and environment feedback always override this skill.