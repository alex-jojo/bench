# Onboarding Letter Preparation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with conditionally required sections based on employee attributes like cross-city moves and relocation support requests.  

## Possible Strategies  
1. Reuse mandatory sections for position/start date and contact details  
2. Include conditional sections based on `cross_city_move` and `support_requested` attributes  
3. Extract field values from the work_order.reference object  
4. Validate section inclusion against policy constraints  
5. Submit the completed letter when all required sections are correctly written  

## Retrieved Lessons  
- **onboarding-section-inclusion-rules**:  
  - If `cross_city_move` or `support_requested` is true, include Section "e" (Relocation Support)  
  - If `support_requested` is true, include Section "x" (Referral Code)  
- **multi-select-ol01-r03**:  
  - Always include mandatory sections "a" (Position/Start Date) and "b" (Contact Details) via reuse  
- **multi-select-ol01-r05**:  
  - Conditional sections must follow exact attribute triggers without duplication  

## Execution Checklist  
1. **Verify mandatory sections**:  
   - Write Section "a" (Position/Start Date) with values from `reference.position` and `reference.start_date`  
   - Write Section "b" (Contact Details) with values from `reference.contact_name`, `reference.contact_email`, and `reference.referral_code`  

2. **Evaluate conditional sections**:  
   - Since `cross_city_move` is true and `support_requested` is true:  
     - Write Section "e" (Relocation Support) with values:  
       `relocation_contact`: `reference.relocation_contact`  
       `relocation_deadline`: `reference.relocation_deadline`  
   - Since `support_requested` is true:  
     - Write Section "x" (Referral Code) with value:  
       `referral_code`: `reference.referral_code`  

3. **Validate policy compliance**:  
   - Confirm no section is included based on more than two attributes  
   - Ensure no duplicate sections are written  

4. **Final submission**:  
   - Call `submit()` only after all required sections are appended with correct field values  

## Cautions  
- **Attribute overlap**: `cross_city_move` and `support_requested` both trigger Section "e" – ensure it is included only once  
- **Field accuracy**: All values must match `work_order.reference` exactly (e.g., `reference.handover_method` for Section "d" if applicable)  
- **Two-attribute rule**: No section should be required by more than two attributes (e.g., `company_equipment` alone triggers Section "d")  
- **No extra sections**: Avoid adding sections not explicitly required by the policy or attribute rules  

Current observations and environment feedback always override this skill.