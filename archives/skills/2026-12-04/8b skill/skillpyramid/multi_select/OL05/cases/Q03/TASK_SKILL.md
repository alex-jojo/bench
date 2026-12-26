# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditionally required sections based on employee attributes and work order data, ensuring all fields match reference values before submission.

## Possible Strategies
1. Evaluate mandatory sections (always required)
2. Apply conditional rules based on attribute values
3. Write sections with exact field values from reference data
4. Submit only when all required sections are correctly included

## Retrieved Lessons
- **Mandatory Sections**: Always include "a" (Position & Start Date) and "b" (Contact Info)
- **Conditional Sections**: 
  - Include "d" (Handover) if `company_equipment` is true
  - Include "f" (Access Slot) if `normally_remote` is true
  - Include "e" (Relocation) only if both `cross_city_move` and `support_requested` are true
- **Field Validation**: All written fields must exactly match reference data
- **Duplicate Prevention**: Ensure no duplicate sections are added to the draft

## Execution Checklist
1. **Verify Mandatory Sections**  
   - Write section "a" with position and start date from reference  
   - Write section "b" with contact name and email from reference  

2. **Evaluate Conditional Sections**  
   - Check `company_equipment` flag (true in this case) → Write section "d" with handover details  
   - Check `normally_remote` flag (false) → Skip section "f"  
   - Check `cross_city_move` and `support_requested` flags (both false) → Skip section "e"  

3. **Validate Fields**  
   - Confirm all written fields exactly match reference data (e.g., training_session, handover_method)  

4. **Submit Letter**  
   - Call `submit()` only after all required sections are correctly written with valid fields  

## Cautions
- Do not include sections like "y" (Benefit Name) unless explicitly required by attribute rules
- Avoid duplicates - each section must be unique in the draft
- Verify all field values match reference data exactly to prevent validation failures
- The current profile ("company equipment") specifically requires section "d" to be included

Current observations and environment feedback always override this skill.