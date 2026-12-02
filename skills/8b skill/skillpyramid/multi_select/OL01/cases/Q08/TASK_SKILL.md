# Onboarding Letter Preparation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with required sections based on employee attributes and submit the completed draft.  

## Possible Strategies  
1. Analyze employee attributes to determine required sections  
2. Write mandatory sections (position/start date/contact details) first  
3. Add conditional sections based on attribute combinations  
4. Verify all fields match reference data exactly  
5. Submit the completed letter when all required sections are included  

## Retrieved Lessons  
- Use conditional logic from `onboarding-section-inclusion-rules` to determine section requirements  
- Reuse mandatory sections for position/start date/contact details via `position-start-date-contact-details`  
- Include Section "e" (Relocation Support) when `support_requested` is true  
- Include Section "x" (Referral Code) when `support_requested` is true  
- Avoid duplicate sections even with correct fields  
- Validate all fields match reference data exactly  

## Execution Checklist  
1. **Check mandatory sections**:  
   - Write Section "a" (Position & Start Date) with `position` and `start_date`  
   - Write Section "b" (Contact Details) with `contact_name`, `contact_email`, and `referral_code`  

2. **Check conditional sections**:  
   - Since `support_requested` is true:  
     - Write Section "e" (Relocation Support) with `relocation_contact`, `relocation_deadline`, and `handover_method`/`handover_date`  
     - Write Section "x" (Referral Code) with `referral_code`  

3. **Verify attribute combinations**:  
   - Check if `cross_city_move` or `normally_remote` require additional sections (not applicable here)  

4. **Final validation**:  
   - Ensure no duplicate sections are added  
   - Confirm all fields match reference data exactly  
   - Call `submit()` when all required sections are included  

## Cautions  
- Do not add sections not specified in the catalog  
- Fields must match reference data exactly (e.g., `access_slot` for remote employees)  
- Duplicates are rejected even with correct fields  
- Always prioritize mandatory sections before conditional ones  
- Submit only when all required sections are correctly written  

Current observations and environment feedback always override this skill.