# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task for onboarding letters, ensuring required sections are included based on flag logic and reference data accuracy.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info) unconditionally
2. Evaluate conditional sections using flag states:
   - Section e (Relocation Support): Requires both `support_requested` and `cross_city_move` to be true
   - Section c (Training Details): Requires `cohort_training` to be true
   - Section d (Equipment Issuance): Requires `company_equipment` to be true
   - Section f (Access Slot): Requires `normally_remote` to be true
3. Populate fields exactly from work_order.reference data for included sections
4. Validate no duplicate sections are included

## Retrieved Lessons
- Universal rule: Sections a and b are always required regardless of flag states
- Conditional inclusion: Sections c-e-f depend on specific flag combinations (e.g., section e requires both support_requested and cross_city_move)
- Field accuracy: Must copy values directly from work_order.reference data (e.g., training_date, relocation_deadline)
- No duplicates: Including any section more than once invalidates the letter

## Execution Checklist
1. Verify work_order.flags: All flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are false
2. Include sections a and b with fields from work_order.reference:
   - Section a: position, start_date
   - Section b: contact_name, contact_email
3. Skip conditional sections (c-e-f) as their required flags are not met
4. Confirm no extra sections are included beyond a and b
5. Use write_section() for each required section with exact field values from reference data
6. Call submit() when draft contains exactly two sections (a and b) with correct fields

## Cautions
- Never include sections not required by flag logic (e.g., section e when cross_city_move is false)
- Field mismatches (e.g., incorrect dates) prevent task success even if all required sections are present
- Duplicate sections invalidate the letter regardless of content accuracy
- Current observation shows no active flags, so only sections a and b should be included

Current observations and environment feedback always override this skill.