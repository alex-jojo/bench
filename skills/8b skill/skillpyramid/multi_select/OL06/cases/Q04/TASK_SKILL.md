# Onboarding Letter Preparation Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Prepare an onboarding letter by including required sections based on employee attributes and populating them with data from the reference material.  

## Possible Strategies  
1. Always include sections a (Position & Start Date) and b (Contact Information) using core employee details  
2. Include section c (Training Session/Date) if `cohort_training` is true  
3. Include section d (Handover Method/Date) if `company_equipment` is true  
4. Exclude sections e (Relocation Support) and g (Benefit Name) unless explicitly required  
5. Validate all sections against the catalog requirements before submission  

## Retrieved Lessons  
- **Core Sections:** Always include sections a and b with position, start date, contact name, and email from reference data  
- **Conditional Sections:**  
  - Include section c when `cohort_training = true`  
  - Include section d when `company_equipment = true`  
  - Exclude section e unless `support_requested = true`  
  - Exclude section g unless benefit_name is explicitly requested  
- **Validation Rules:** Ensure no duplicate sections and all fields match catalog requirements  

## Execution Checklist  
1. **Verify Core Sections:**  
   - Confirm sections a and b are included with correct fields (position, start date, contact name, email)  
2. **Check Conditional Flags:**  
   - If `cohort_training = true` → Include section c with training_session and training_date  
   - If `company_equipment = true` → Include section d with handover_method and handover_date  
3. **Validate Exclusions:**  
   - Ensure sections e and g are omitted when their respective conditions are not met  
4. **Confirm Uniqueness:**  
   - Check draft for duplicate sections (only one instance of each required section)  
5. **Final Submission:**  
   - Call `submit()` only when all required sections have correct fields and no duplicates exist  

## Cautions  
- Do not omit sections a and b under any circumstances  
- Conditional sections must follow exact attribute dependencies (e.g., `company_equipment = true` for section d)  
- Ensure reference data fields match the catalog's required field names and values  
- Avoid including sections e or g unless their specific conditions are explicitly met  
- If any section write fails, retry with corrected fields before proceeding  

Current observations and environment feedback always override this skill.