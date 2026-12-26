# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task for onboarding letters, determining required sections based on flag logic and reference data accuracy

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include section e (Relocation Support) when both `support_requested` and `cross_city_move` are true
3. Verify all field values match the reference data exactly for included sections
4. Ensure no duplicate sections are included

## Retrieved Lessons
- Universal rule for section inclusion based on flag logic (onboarding-letter-section-policy)
- Sections a and b are unconditional requirements (onboarding-section-inclusion-policy)
- Section e requires both `support_requested` and `cross_city_move` to be true (multi-select-ol04-r02, multi-select-ol04-r05)

## Execution Checklist
1. Parse work_order flags: 
   - `cross_city_move`: true
   - `support_requested`: true
   - `cohort_training`: false
   - `company_equipment`: false
   - `normally_remote`: false

2. Reference data fields available:
   - position: "Project Analyst"
   - start_date: "2027-03-08"
   - contact_name: "Alex Reed"
   - contact_email: "alex.reed@example.org"
   - relocation_contact: "Jo Vale"
   - relocation_deadline: "2027-03-15"

3. Write required sections:
   - Section a: Use position and start_date from reference
   - Section b: Use contact_name and contact_email
   - Section e: Use relocation_contact and relocation_deadline

4. Validate:
   - No sections other than a, b, and e are required
   - All fields match reference data exactly
   - No duplicate sections

5. Submit when all required sections are correctly included

## Cautions
- Strictly follow policy to avoid extra/duplicate sections which result in zero credit
- Field mismatches (e.g., incorrect dates) prevent task success even if all required sections are present
- Unconditional sections a and b must always be included regardless of flag states
- Current observation shows `company_equipment` and `normally_remote` are false, so no equipment or remote-work sections are needed

Current observations and environment feedback always override this skill.