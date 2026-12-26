# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and submit the completed draft.

## Possible Strategies
1. Identify required sections using the policy that links sections to at most two attributes
2. Write sections with correct field values from the work_order reference
3. Submit the completed draft with exactly one copy of each required section

## Retrieved Lessons
- Sections a (Position & Start Date) and b (Contact Info) are always required
- Sections d (Handover Details) and e (Relocation Support) are required when cross_city_move and support_requested are true
- Section c (Training) is excluded when cohort_training is false
- Section f (Benefit/Voucher) is not required in this scenario

## Execution Checklist
1. Verify cross_city_move and support_requested flags are both true
2. Write section a with position and start_date from reference
3. Write section b with contact_name and contact_email from reference
4. Write section d with handover_method, handover_date, and relocation_contact from reference
5. Write section e with relocation_deadline from reference
6. Confirm no duplicate sections are added
7. Submit the draft when all required sections are correctly written

## Cautions
- Ensure all fields are taken directly from the reference data
- Avoid adding sections not required by the policy
- Do not include section c when cohort_training is false
- Verify section e is only added when support_requested is true
- Reserve one call to submit after all sections are written

Current observations and environment feedback always override this skill.