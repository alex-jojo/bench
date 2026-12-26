# Onboarding Letter Preparation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with conditionally required sections based on employee attributes and submit the completed draft.  

## Possible Strategies  
1. Reuse mandatory sections (Position/Start Date, Contact Info) from always-required-sections  
2. Include conditional sections based on attribute values:  
   - Section E (Relocation Support) if `support_requested` is true  
   - Section D (Handover Details) if `cross_city_move` is false  
   - Section F (Access Slot) if `normally_remote` is true  
3. Validate all fields against reference data before writing  
4. Submit only when all required sections are correctly included  

## Retrieved Lessons  
- **multi-select-ol12-r08**: Include Section E with relocation details when `support_requested` is true  
- **multi-select-ol12-r10**: Use exact reference values for conditional sections  
- **multi-select-ol12-r14**: Prioritize attribute-based section inclusion while reusing foundational sections  

## Execution Checklist  
1. **Verify mandatory sections**:  
   - Write Section A (Position/Start Date) using reference data  
   - Write Section B (Contact Information) using reference data  
2. **Check conditional attributes**:  
   - `support_requested` is **true** → Include Section E with:  
     - `relocation_contact`: "Jo Vale"  
     - `relocation_deadline`: "2027-03-08"  
   - `cross_city_move` is **false** → Include Section D with:  
     - `handover_method`: "desk pickup"  
     - `handover_date`: "2027-02-27"  
   - `normally_remote` is **false** → Skip Section F  
3. **Validate fields**:  
   - Confirm all written fields exactly match reference data  
   - Ensure no duplicate sections are included  
4. **Submit**:  
   - Call `submit()` when all required sections are correctly written  

## Cautions  
- Do not include excluded sections like "Y" (Benefit Name)  
- Avoid writing sections if their conditions are not met  
- Always validate fields against reference data before writing  
- Reserve one call for submission to ensure completion  

Current observations and environment feedback always override this skill.