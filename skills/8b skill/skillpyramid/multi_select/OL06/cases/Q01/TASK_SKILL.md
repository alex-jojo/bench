# Onboarding Letter Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates complete onboarding letters by selecting required sections based on employee attributes and populating them with reference data from the work order

## Possible Strategies
1. Identify required sections using flag-based conditions from the work order flags
2. Extract field values from the reference data section
3. Write sections using the write_section tool with exact field names and values
4. Submit the completed letter when all required sections are correctly included

## Retrieved Lessons
- **core-employee-details**: Always include sections a (Position & Start Date) and b (Contact Information) with exact fields
- **multi-select-ol06-r09**: Conditional sections are included based on flag values (cohort_training, cross_city_move, etc.)
- **onboarding-essential-sections**: Mandatory sections must be included exactly once with correct fields
- **multi-select-ol06-r15**: Section e (Relocation Contact & Deadline) requires cross_city_move or support_requested to be true
- **multi-select-ol06-r08**: Section f (Access Slot) requires normally_remote to be true

## Execution Checklist
1. **Verify flags**: Check work_order.flags for cohort_training, cross_city_move, support_requested, normally_remote, company_equipment
2. **Always include**:
   - Section a (Position & Start Date) with position and start_date fields
   - Section b (Contact Information) with contact_name and contact_email fields
3. **Conditionally include**:
   - Section e (Relocation Contact & Deadline) if cross_city_move or support_requested is true
   - Section f (Access Slot) if normally_remote is true
   - Section d (Handover Method & Date) if handover_method or handover_date are present
   - Section c (Training Session) if cohort_training is true
   - Section g (Benefit Name) if benefit_name is explicitly requested
4. **Exclude**:
   - Section c if cohort_training is false
   - Section g if benefit_name is not requested
5. **Validate**:
   - Ensure no duplicate sections in draft
   - Confirm all fields in required sections match reference data
   - Check flag conditions for conditional sections
6. **Submit**:
   - Call submit() only when all required sections are correctly included with proper fields
   - Ensure exactly one copy of each required section in draft

## Cautions
- All flags are currently false, so only mandatory sections a and b will be included
- No conditional sections (e, f, d, c, g) will be added due to false flags
- Must verify reference data contains required fields for sections a and b
- Ensure no duplicate sections are added to draft
- Submit only after confirming all required sections are correctly included

Current observations and environment feedback always override this skill.