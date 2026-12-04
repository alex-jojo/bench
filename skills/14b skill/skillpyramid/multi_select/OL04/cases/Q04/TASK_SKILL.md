# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation task for onboarding letters, determining required sections based on flag logic and reference data accuracy

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Conditionally include sections based on flag evaluation:
   - Section c (Training Details) if `cohort_training` is true
   - Section d (Equipment Issuance) if `company_equipment` is true
3. Exclude sections e (Relocation Support) and f (Access Slot) when their triggering flags (`support_requested` and `normally_remote`) are false
4. Populate fields exactly from work_order.reference

## Retrieved Lessons
- onboarding-letter-section-policy: Provides universal rule logic for section inclusion based on flag conditions
- onboarding-section-inclusion-policy: Abstracts flag-based section inclusion rules
- multi-select-ol04-r05: Confirms sections a/b are always required, d is included with company_equipment=true
- multi-select-ol04-r14: Validates section c inclusion with cohort_training=true and field matching from reference

## Execution Checklist
1. Verify flags: `cohort_training=true`, `company_equipment=true`, others false
2. Write section a with fields: position="Project Analyst", start_date="2027-02-01"
3. Write section b with fields: contact_name="Alex Reed", contact_email="alex.reed@example.org"
4. Write section c with fields: training_session="TR-7317", training_date="2027-02-04"
5. Write section d with fields: handover_method="desk pickup", handover_date="2027-01-29"
6. Confirm no extra sections (e/f) are included
7. Call submit() when all required sections are correctly appended

## Cautions
- Must strictly follow flag-based inclusion rules to avoid extra/duplicate sections
- Field values must exactly match reference data (e.g., "desk pickup" not "desk pickup ")
- Submission requires complete and correct draft with no missing sections
- Duplicate sections invalidate the letter even if fields are correct
- Task success depends on all required sections being present once with correct fields

Current observations and environment feedback always override this skill.