# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and submit the completed letter.

## Possible Strategies
1. Analyze work_order flags and reference data to identify applicable sections
2. Write required sections using write_section tool with correct field values
3. Submit the letter when all required sections are properly included

## Retrieved Lessons
- **Section 'a' (Position & Start Date)** is always required (from multi-select-ol11-r01, r05, r08)
- **Section 'b' (Contact Info)** is always required (from multi-select-ol11-r01, r05, r08)
- **Section 'e' (Relocation Details)** required if `support_requested` is true (from multi-select-ol11-r01, r09)
- **Section 'd' (Handover Details)** required if `cross_city_move` is true (from multi-select-ol11-r02, r07)
- **Section 'f' (Access Slot)** required if `normally_remote` is true (from multi-select-ol11-r02, r05)

## Execution Checklist
1. **Check attributes**: 
   - `support_requested` is true (required section 'e')
   - `cross_city_move` is false (no section 'd' needed)
   - `normally_remote` is false (no section 'f' needed)
   - `cohort_training` is false (no section 'c' needed)
   - `company_equipment` is false (no section 'd' needed)

2. **Write required sections**:
   - Call `write_section('a', {position: 'Design Assistant', start_date: '2027-03-01'})`
   - Call `write_section('b', {contact_name: 'Casey Moss', contact_email: 'casey.moss@example.org'})`
   - Call `write_section('e', {relocation_contact: 'Jo Vale', relocation_deadline: '2027-03-08'})`

3. **Submit letter**:
   - Call `submit()` after all required sections are written

## Cautions
- Ensure no duplicate sections are written
- Verify all fields match reference data exactly
- Do not include sections not required by attribute conditions
- Reserve one call for submission
- Current observation shows `support_requested` is true, requiring section 'e'