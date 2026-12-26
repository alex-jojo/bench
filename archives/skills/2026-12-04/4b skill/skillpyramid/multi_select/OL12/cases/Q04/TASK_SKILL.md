# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required onboarding letter sections based on employee attributes and work order flags.

## Possible Strategies
1. Evaluate cohort_training, company_equipment, and other flags against section requirements
2. Map attributes to section fields using reference data
3. Include only required sections with correct field values

## Retrieved Lessons
- **multi-select-ol12-r19**: Attribute-based section inclusion logic (sections a, b, c, d, f required)
- **multi-select-ol12-r07**: Work order flag analysis (section e excluded when support_requested is false)
- **multi-select-ol12-r15**: Section inclusion rules (section f required when normally_remote is false)

## Execution Checklist
1. **Section a (Position & Start Date)**  
   - Include if position/start_date are explicitly provided  
   - Fields: position="Project Analyst", start_date="2027-02-01"

2. **Section b (Contact Info)**  
   - Always required  
   - Fields: contact_name="Alex Reed", contact_email="alex.reed@example.org"

3. **Section c (Training)**  
   - Include if cohort_training is true  
   - Fields: training_session="TR-7317", training_date="2027-02-04"

4. **Section d (Handover)**  
   - Include if company_equipment is true  
   - Fields: handover_method="desk pickup", handover_date="2027-01-29"

5. **Section f (Access Slot)**  
   - Include if normally_remote is false  
   - Fields: access_slot="2027-02-01 14:00 UTC", referral_code="REF-7378", benefit_name="book voucher"

## Cautions
- Avoid including sections for attributes that are false (e.g., support_requested: false excludes section e)
- Ensure field values match reference data exactly
- Do not include sections for attributes that are not explicitly required by the policy
- Verify that all required sections are included once and only once