# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring field accuracy and policy compliance.

## Possible Strategies
1. Evaluate employee attributes to determine required sections
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter when all requirements are met

## Retrieved Lessons
- Always include Section a (Position & Start Date) and Section b (Contact Name & Email)
- Include Section d (Handover Method & Date) when company_equipment is true
- Verify field values match reference data exactly
- Avoid duplicate sections and unnecessary additions

## Execution Checklist
1. **Evaluate Attributes**: 
   - Check `company_equipment` (true) → requires Section d
   - Other attributes (false) → no additional sections needed

2. **Write Sections**:
   - Write Section a with position and start date from reference
   - Write Section b with contact name and email from reference
   - Write Section d with handover method and date from reference

3. **Validate**:
   - Confirm all required sections are included once
   - Ensure field values match reference data exactly
   - Check for duplicate sections

4. **Submit**:
   - Call submit() when all sections are correctly written

## Cautions
- Incorrect field values (e.g., wrong dates) cause task failure
- Duplicate sections are invalid even if first copy is correct
- Always prioritize current observation data over generic rules
- Section e (Relocation) and f (Access Slot) may require additional checks if attributes change

Current observations and environment feedback always override this skill.