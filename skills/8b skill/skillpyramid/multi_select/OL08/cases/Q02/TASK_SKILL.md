# Onboarding Letter Generation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter by selecting required sections based on employee attributes, populating them with reference data, and submitting the completed letter.  

## Possible Strategies  
1. Reuse foundational sections for all employees (sections a and b)  
2. Add conditional sections based on attribute values  
3. Verify field values match reference data exactly  
4. Submit the letter only when all required sections are correctly included  

## Retrieved Lessons  
- **multi-select-ol08-r05**: Always include sections a (position/start date) and b (contact details) via reuse  
- **multi-select-ol08-r16**: Add section c (training details) when `cohort_training` is true  
- **multi-select-ol08-r18**: Avoid adding sections d, e, f when their corresponding flags are false  
- **multi-select-ol08-r09**: Ensure no duplicate sections and fields match reference data exactly  

## Execution Checklist  
1. **Reuse foundational sections**  
   - Call `[reuse skill: always-required-sections]` to include sections a and b with position, start date, contact name, and email  

2. **Check conditional attributes**  
   - If `cohort_training` is true (current value: true):  
     - Write section "c" with fields:  
       - `training_session`: "TR-9687"  
       - `training_date`: "2027-01-20"  

3. **Verify no other conditions apply**  
   - Since `cross_city_move`, `support_requested`, `normally_remote`, and `company_equipment` are false, skip sections d, e, f, g  

4. **Final submission**  
   - Call `submit()` only after all required sections are written with correct fields  

## Cautions  
- Do not add sections unless their corresponding flag is true  
- Ensure all fields match the reference data exactly (e.g., "TR-9687" for training_session)  
- Reserve the final call for `submit()` after verifying all sections are correct  
- Avoid duplicates by checking the draft before writing each section  

Current observations and environment feedback always override this skill.