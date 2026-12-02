# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare onboarding letters by determining required sections and field values based on employee attributes and reference data.

## Possible Strategies
Evaluate each catalog section against policy rules using employee attributes (cohort_training, company_equipment, etc.) to determine inclusion. Populate fields from work_order.reference data for applicable sections. Submit when all required sections are correctly appended.

## Retrieved Lessons
- **multi-select-ol01-r08**: Cohort training triggers training session section inclusion
- **multi-select-ol01-r12**: Training date and session details are mandatory fields when cohort_training=true
- **multi-select-ol01-r20**: Verify handover method and date fields when present in reference data
- **multi-select-ol01-r12**: Sections a (position/start date) and b (contact info) are always required
- **multi-select-ol01-r07**: Section c (training details) is required when cohort_training=true

## Execution Checklist
1. **Always include sections a and b**:
   - Section `a`: Use position and start_date from work_order.reference
   - Section `b`: Use contact_name and contact_email from work_order.reference

2. **Conditionally include section c**:
   - When `cohort_training` is true, include section `c` with training_session and training_date from reference data

3. **Exclude other sections**:
   - Do not include section `d` (handover details) as `company_equipment` is false
   - Do not include section `e` (relocation details) as `cross_city_move` and `support_requested` are false
   - Do not include section `f` (access slot) as `normally_remote` is false

4. **Verify field values**:
   - Ensure all fields exactly match values in work_order.reference
   - Avoid adding sections not required by policy rules

5. **Submit when complete**:
   - Call submit() after appending sections a, b, and c with correct fields

## Cautions
- Must avoid adding sections not required by policy rules (e.g., referral_code when support_requested is false)
- Fields must exactly match reference data values (e.g., access_slot must use exact date from work_order)
- Duplicate sections or incorrect field values invalidate the letter
- Always verify that no required sections are missing based on current flags

Current observations and environment feedback always override this skill.