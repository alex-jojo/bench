# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation-policy for onboarding letters, determining required sections based on flag logic and reference data accuracy

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include other sections based on flag states:
   - Section c (Training Details) if `cohort_training` is true
   - Section d (Equipment Issuance) if `company_equipment` is true
   - Section e (Relocation Support) if both `support_requested` and `cross_city_move` are true
   - Section f (Access Slot) if `normally_remote` is true
3. Copy fields exactly from reference data for included sections
4. Validate no duplicate sections are included

## Retrieved Lessons
- Universal rule for section inclusion based on flag logic (onboarding-letter-section-policy)
- Always include sections a and b regardless of flags (multi-select-ol04-r05, multi-select-ol04-r14)
- Section c (Training Details) is required when `cohort_training` is true (multi-select-ol04-r08, multi-select-ol04-r14)
- Section e (Relocation Support) requires both `support_requested` and `cross_city_move` to be true (onboarding-letter-section-policy)
- Section f (Access Slot) depends on `normally_remote` flag (multi-select-ol04-r05, multi-select-ol04-r14)

## Execution Checklist
1. Verify flags: `cohort_training=true`, others false
2. Write section a with fields: position="Office Coordinator", start_date="2027-01-18"
3. Write section b with fields: contact_name="Casey Moss", contact_email="casey.moss@example.org"
4. Write section c with fields: training_session="TR-9687", training_date="2027-01-20"
5. Confirm no other sections are required based on flag states
6. Submit when all required sections are complete with accurate fields

## Cautions
- Strictly follow policy rules for section inclusion
- Ensure field values match reference data exactly
- Avoid adding unnecessary sections (e.g., section e when support_requested is false)
- Duplicate sections invalidate the letter
- Field mismatches prevent task success even with correct sections

Current observations and environment feedback always override this skill.