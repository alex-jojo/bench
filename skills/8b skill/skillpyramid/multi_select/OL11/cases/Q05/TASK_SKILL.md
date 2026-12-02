# Onboarding Letter Section Inclusion and Writing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by selecting required sections based on employee attributes, populate fields from reference data, and submit the completed letter.

## Possible Strategies
1. Analyze employee attributes (cohort_training, normally_remote, etc.) to determine required sections
2. Extract field values from work_order.reference matching the selected sections
3. Write sections using write_section tool with exact field values
4. Submit final letter when all required sections are correctly included

## Retrieved Lessons
- **Always Required Sections**: 
  - Section 'a' (Position & Start Date) and 'b' (Contact Info) are mandatory for all employees (confirmed in R13, R17, R18)
- **Conditional Sections**: 
  - Section 'c' (Training Details) is required if `cohort_training` is true (R13)
  - Section 'f' (Access Slot) is required if `normally_remote` is true (R13, R08)
- **Excluded Sections**: 
  - Section 'd' (Handover) and 'e' (Relocation) are excluded when `cross_city_move` and `support_requested` are false (R17, R18)

## Execution Checklist
1. **Verify Attributes**: 
   - Check `cohort_training` (true) and `normally_remote` (true) from work_order.flags
2. **Select Sections**: 
   - Write sections 'a' (always required), 'b' (always required), 'c' (cohort_training=true), and 'f' (normally_remote=true)
3. **Populate Fields**: 
   - For section 'a': use position and start_date from reference
   - For section 'b': use contact_name and contact_email from reference
   - For section 'c': use training_session and training_date from reference
   - For section 'f': use access_slot and benefit_name from reference
4. **Submit Letter**: 
   - Call submit() after all required sections are written with correct fields

## Cautions
- **Field Accuracy**: Ensure exact match between reference values and written fields
- **Section Uniqueness**: Avoid duplicates by verifying section IDs before writing
- **Attribute Dependencies**: 
  - Section 'f' may also depend on `normally_remote` being true (confirmed in R13)
  - Section 'c' is only required when `cohort_training` is true (R13)
- **Submission Timing**: Reserve final submit() call until all sections are correctly written

Current observations and environment feedback always override this skill.