# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by evaluating conditional section inclusion rules and writing required sections with correct fields from work order reference data.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Write required sections using `write_section` with exact reference field values
3. Submit the completed letter when all required sections are correctly written

## Retrieved Lessons
- **Mandatory Sections**: Always include sections "a" (Position & Start Date) and "b" (Contact Info)
- **Conditional Sections**: Include section "c" (Training) when `cohort_training` is true
- **Field Validation**: Use exact values from reference data for all fields
- **Section Exclusion**: Avoid unneeded sections like "d", "e", "f", or "y" unless attributes require them

## Execution Checklist
1. **Verify Attributes**: 
   - `cohort_training` is true → section "c" required
   - `company_equipment` is false → section "d" not required
   - `cross_city_move` is false → section "e" not required
   - `normally_remote` is false → section "f" not required
   - `support_requested` is false → section "y" not required

2. **Write Sections**:
   - **Section "a"**: 
     - Fields: position="Office Coordinator", start_date="2027-01-18"
   - **Section "b"**: 
     - Fields: contact_name="Casey Moss", contact_email="casey.moss@example.org"
   - **Section "c"**: 
     - Fields: training_session="TR-9687", training_date="2027-01-20"

3. **Submit Letter**: 
   - Call `submit()` after writing all required sections

## Cautions
- Do not include unneeded sections like "d", "e", "f", or "y"
- Ensure field values exactly match reference data
- Avoid duplicate sections (only one copy of each required section)
- Verify all required sections are included before submission
- The current profile's `cohort_training` = true requires section "c"

Current observations and environment feedback always override this skill.