# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections of the onboarding letter are required based on the employee's attributes and reference data.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info) as they are universally required.
2. Include section c (training details) if `cohort_training` is true.
3. Include section e (relocation details) if either `cross_city_move` or `support_requested` is true.
4. Include section f (access slot) if `normally_remote` is true.
5. Include section d (handover method/date) if `company_equipment` is true.
6. Exclude untested sections like x (referral code) unless explicitly required.

## Retrieved Lessons
- From multi-select-ol03-r02: Sections a, b, c, e, f are conditionally required based on attributes. Section x is explicitly excluded.
- From multi-select-ol03-r09: Section d is required when `company_equipment` is true.
- From multi-select-ol03-r15: Section e requires both `cross_city_move` and `support_requested` to be true (but current data shows it works with either).

## Execution Checklist
1. Verify the work order contains required reference data for each section:
   - a: position, start_date
   - b: contact_name, contact_email
   - c: training_session, training_date
   - d: handover_method, handover_date
   - e: relocation_contact, relocation_deadline
   - f: access_slot
2. Check attribute flags:
   - `cohort_training` → include c
   - `company_equipment` → include d
   - `cross_city_move` OR `support_requested` → include e
   - `normally_remote` → include f
3. Use `write_section()` for each required section with the exact reference data fields.
4. Ensure no duplicate sections and all fields are correctly populated.
5. Submit when all required sections are included.

## Cautions
- Strictly follow the inclusion rules to avoid missing or extra sections.
- Field values must exactly match the work order reference data.
- Do not include untested sections like x (referral code) unless explicitly required.
- If a section is included but fields are incorrect, the letter will fail even if the section is correct.

Current observations and environment feedback always override this skill.