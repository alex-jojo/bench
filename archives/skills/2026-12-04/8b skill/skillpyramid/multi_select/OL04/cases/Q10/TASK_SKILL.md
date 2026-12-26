# Onboarding Letter Preparation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring field accuracy and policy compliance.  

## Possible Strategies  
1. Identify required sections using attribute-based rules from the policy.  
2. Extract field values from the reference sheet.  
3. Use `write_section` to append valid sections with exact field values.  
4. Submit the letter once all required sections are correctly included.  

## Retrieved Lessons  
- **onboarding-letter-section-inclusion-rules**:  
  - Always include Section a (Position & Start Date) and Section b (Contact Name & Email).  
  - Include Section c (Training Session & Date) if `cohort_training` is true.  
  - Include Section e (Relocation Contact & Deadline) if `support_requested` is true.  
  - Verify all fields match reference data exactly (e.g., dates, names).  
  - Avoid duplicates; each section must be unique.  

## Execution Checklist  
1. **Validate Attributes**:  
   - `cohort_training` = true → Include Section c.  
   - `support_requested` = true → Include Section e.  
   - `company_equipment` = false → Skip Section d.  
   - `normally_remote` = false → Skip Section f.  

2. **Write Sections**:  
   - **Section a**: Use `write_section("a", { "position": "Design Assistant", "start_date": "2027-03-15" })`.  
   - **Section b**: Use `write_section("b", { "contact_name": "Sam Dale", "contact_email": "sam.dale@example.org" })`.  
   - **Section c**: Use `write_section("c", { "training_session": "TR-5693", "training_date": "2027-03-18" })`.  
   - **Section e**: Use `write_section("e", { "relocation_contact": "Jo Vale", "relocation_deadline": "2027-03-22" })`.  

3. **Submit Letter**:  
   - Call `submit()` after all required sections are added with correct fields.  

## Cautions  
- **Field Accuracy**: Incorrect values (e.g., wrong dates) invalidate the letter.  
- **Duplicates**: Writing the same section twice causes task failure.  
- **Policy Compliance**: No section should depend on more than two attributes.  
- **Unresolved Dependencies**: Section e may also require `cross_city_move` if `support_requested` is false, but this case is not applicable here.  

Current observations and environment feedback always override this skill.