# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by selecting required sections based on employee attributes and writing them with correct fields from reference data.

## Possible Strategies
1. Evaluate employee attributes against policy rules to determine required sections
2. Extract field values from reference data matching the required sections
3. Write sections using the write_section tool with correct field values
4. Submit the completed letter when all required sections are properly written

## Retrieved Lessons
- Always include sections 'a' (Position & Start Date) and 'b' (Contact Info) regardless of attributes
- Include section 'c' (Training Details) if `cohort_training` is true
- Include section 'e' (Relocation Details) if both `cross_city_move` and `support_requested` are true
- Include section 'f' (Access Slot) if `normally_remote` is true
- Verify all fields match reference data exactly

## Execution Checklist
1. Check `cohort_training` flag:
   - If true, write section 'c' with training_session and training_date from reference
2. Write section 'a' with position and start_date from reference
3. Write section 'b' with contact_name and contact_email from reference
4. Verify no other sections are required based on attribute combinations
5. Call submit() when all required sections are written correctly

## Cautions
- Do not include sections not required by policy rules
- Ensure all fields match reference data exactly
- Only call submit() after verifying all required sections are present with correct fields
- The current observation shows `cohort_training` is true, requiring section 'c' in addition to always-required sections 'a' and 'b'

Current observations and environment feedback always override this skill.