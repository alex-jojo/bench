# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes and work order data, using the write_section and submit tools.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Write required sections with exact field values from reference data
3. Submit when all required sections are correctly included

## Retrieved Lessons
- **Mandatory Sections**: Always include "a" (Position & Start Date) and "b" (Contact Info)
- **Conditional Sections**: 
  - Include "c" (Training) if `cohort_training` is true
  - Include "d" (Handover) if `company_equipment` is true
  - Include "e" (Relocation) only if both `cross_city_move` and `support_requested` are true
  - Include "f" (Access Slot) if `normally_remote` is true
- **Field Validation**: All fields must exactly match reference data
- **Duplicate Prevention**: Ensure no duplicate sections in the draft

## Execution Checklist
1. **Check Attributes**:
   - `cohort_training` = true ✅
   - `company_equipment` = true ✅
   - `cross_city_move` = false ❌
   - `support_requested` = false ❌
   - `normally_remote` = false ❌

2. **Required Sections**:
   - Write Section "a" with: position, start_date
   - Write Section "b" with: contact_name, contact_email
   - Write Section "c" with: training_session, training_date (due to `cohort_training` = true)
   - Write Section "d" with: handover_method, handover_date (due to `company_equipment` = true)

3. **Validation Steps**:
   - Confirm no unneeded sections (e.g., "e", "f")
   - Verify all fields match reference data exactly
   - Ensure sections are unique in the draft

4. **Submission**:
   - Call submit() after all required sections are correctly included

## Cautions
- Do not include sections like "e" or "f" when their conditional attributes are false
- Ensure field values match reference data exactly (e.g., "TR-7317" for training_session)
- Avoid duplicate sections - each section ID must appear only once
- Submit only after validating all sections are correctly included

Current observations and environment feedback always override this skill.