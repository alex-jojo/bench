# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes, populate fields from work order data, and submit the completed letter.

## Possible Strategies
1. Evaluate section inclusion rules based on employee attributes
2. Extract field values from work order reference data
3. Validate section requirements against policy constraints
4. Execute write_section calls in correct order
5. Submit the final letter when all required sections are included

## Retrieved Lessons
- **Section a (Position & Start Date):** Always required (from onboarding-letter-section-inclusion-rules)
- **Section b (Contact Info):** Always required (from onboarding-letter-section-inclusion-rules)
- **Section f (Access Slot):** Required when normally_remote is true (from onboarding-letter-section-inclusion-pattern)
- **Section d (Handover):** Required if company_equipment is true (from multi-select-ol05-r04)
- **Section e (Relocation):** Required only if cross_city_move and support_requested are both true (from onboarding-letter-section-inclusion-rules)

## Execution Checklist
1. **Verify mandatory sections**  
   - Write section "a" with position and start_date from reference data  
   - Write section "b" with contact_name and contact_email from reference data  

2. **Check conditional sections**  
   - Since normally_remote is true, write section "f" with access_slot from reference data  
   - Check if company_equipment is true (it's false in this case)  
   - Check if cross_city_move and support_requested are both true (they're both false)  

3. **Validate fields**  
   - Ensure all fields match reference data exactly  
   - Confirm no duplicate sections are written  

4. **Submit the letter**  
   - Call submit() after all required sections are written  

## Cautions
- Avoid including section "e" since cross_city_move is false  
- Do not include section "d" since company_equipment is false  
- Reserve final submit() call until all sections are validated  
- Ensure all fields match reference data exactly to avoid rejection  

Current observations and environment feedback always override this skill.