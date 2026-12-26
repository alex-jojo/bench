# Onboarding Letter Preparation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring field accuracy and policy compliance.  

## Possible Strategies  
1. **Identify required sections** using attribute-based rules from the reference data.  
2. **Populate fields** from the work order reference for each required section.  
3. **Write sections** using `write_section` for valid sections with correct fields.  
4. **Submit** the letter once all required sections are written with accurate fields.  

## Retrieved Lessons  
- **Always Required Sections**:  
  - Section a (Position & Start Date) and Section b (Contact Name & Email) are mandatory regardless of attributes.  
- **Conditional Sections**:  
  - Section c (Training Session & Date) is required if `cohort_training` is true.  
- **Field Accuracy**: All fields must match reference data exactly (e.g., dates, names).  
- **Uniqueness**: Duplicate sections invalidate the letter.  

## Execution Checklist  
1. **Check employee attributes**:  
   - `cohort_training` is true → Section c is required.  
   - Other flags (`company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`) are false → Sections d, e, f are not required.  
2. **Write Section a**:  
   - Fields: `position` = "Office Coordinator", `start_date` = "2027-01-18".  
3. **Write Section b**:  
   - Fields: `contact_name` = "Casey Moss", `contact_email` = "casey.moss@example.org".  
4. **Write Section c**:  
   - Fields: `training_session` = "TR-9687", `training_date` = "2027-01-20".  
5. **Verify no duplicates** and all fields match reference data.  
6. **Call `submit()`** after writing all required sections.  

## Cautions  
- **Field accuracy**: Incorrect values (e.g., wrong dates) cause task failure.  
- **Unnecessary sections**: Adding sections not required by attributes (e.g., Section e) results in zero reward.  
- **Duplicates**: Writing the same section twice invalidates the letter.  
- **Policy compliance**: Ensure no section depends on more than two attributes.  

Current observations and environment feedback always override this skill.