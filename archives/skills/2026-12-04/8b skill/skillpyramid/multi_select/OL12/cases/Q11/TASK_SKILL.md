# Onboarding Letter Generation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with conditionally required sections based on employee attributes (company_equipment, cross_city_move, normally_remote) and mandatory sections from reference data.  

## Possible Strategies  
1. Include mandatory sections (Position/Start Date, Contact Info) via reused skill  
2. Add conditional sections based on attribute values:  
   - Section F (Access Slot) if normally_remote is true  
   - Section G (Benefit Name) if company_equipment is true  
   - Section E (Relocation Support) if cross_city_move is true and support_requested is true  
3. Verify all fields match reference data exactly  
4. Submit when all required sections are properly included  

## Retrieved Lessons  
- Mandatory sections (A/B) must always be included via the always-required-sections skill  
- Conditional sections depend on attribute combinations:  
  - Section E requires cross_city_move: true AND support_requested: true  
  - Section F requires normally_remote: true  
  - Section G requires company_equipment: true  
- All field values must match reference data exactly (e.g., access_slot: "2027-03-22 14:00 UTC")  

## Execution Checklist  
1. **Verify mandatory sections**:  
   - Write Section A (Position & Start Date) with values from reference  
   - Write Section B (Contact Information) with values from reference  

2. **Check conditional attributes**:  
   - **company_equipment**: true → Include Section G (Benefit Name) with value "museum pass"  
   - **normally_remote**: true → Include Section F (Access Slot) with value "2027-03-22 14:00 UTC"  
   - **cross_city_move**: true + **support_requested**: false → Skip Section E  

3. **Validate fields**:  
   - Confirm all written sections match reference data exactly  
   - Ensure no duplicate sections are included  

4. **Submit**:  
   - Call submit() when all required sections are included with correct fields  

## Cautions  
- Do not include Section E if support_requested is false (even with cross_city_move: true)  
- Always verify field values against reference data (e.g., handover_date must be "2027-03-22")  
- Reserve one call for submission; avoid premature submission with incomplete sections  
- If any section fails validation, discard the draft and restart  

Current observations and environment feedback always override this skill.