# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with the correct sections and fields based on employee attributes and work order data.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Extract relevant field values from work order reference data
3. Validate section inclusion against policy constraints
4. Submit the complete letter with all required sections

## Retrieved Lessons
- **Mandatory Sections**: Always include sections "a" (Position & Start Date) and "b" (Contact Info)
- **Conditional Sections**: 
  - Include section "f" (Access Slot) when `cross_city_move` is true
  - Include section "e" (Relocation) only if both `cross_city_move` and `support_requested` are true
  - Include section "c" (Training) if `cohort_training` is true
  - Include section "d" (Handover) if `company_equipment` is true

## Execution Checklist
1. **Attribute Analysis**:
   - Confirm `cross_city_move` is true (current observation)
   - Check other flags: `support_requested` is false, `normally_remote` is false

2. **Section Determination**:
   - Must include sections "a", "b", and "f" (per cross_city_move rule)
   - Exclude sections "c", "d", and "e" due to false flags

3. **Field Extraction**:
   - Section "a" fields: position="Project Analyst", start_date="2027-02-22"
   - Section "b" fields: contact_name="Robin Hale", contact_email="robin.hale@example.org"
   - Section "f" fields: access_slot="2027-02-22 14:00 UTC"

4. **Validation**:
   - Ensure no duplicate sections
   - Verify all fields match reference data exactly
   - Confirm no unneeded sections (e.g., "e", "d", "y")

5. **Submission**:
   - Call `submit()` after appending all required sections with correct fields

## Cautions
- Incorrect section inclusion will cause submission failure
- Field value mismatches will invalidate sections
- Duplicate sections are rejected by the system
- Current observation overrides all default rules

Current observations and environment feedback always override this skill.