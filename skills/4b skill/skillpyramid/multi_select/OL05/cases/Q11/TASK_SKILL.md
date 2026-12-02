# Onboarding Letter Section Inclusion Policy Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter that includes exactly the required sections based on employee attributes and work order data.

## Possible Strategies
1. Evaluate the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections.
2. Use the reference data to populate fields for required sections.
3. Ensure no duplicate sections and that all required sections are included.

## Retrieved Lessons
- **Always required sections**: Position/start_date (section a), contact info (section b).
- **Conditional sections**: 
  - `cross_city_move` → Handover method/date (section d).
  - `normally_remote` → Access slot (section f).
- **Excluded if attributes are false**: Sections related to attributes not met (e.g., no cross-city move → no relocation sections).

## Execution Checklist
1. **Check attributes**:
   - `cohort_training`: false → No training section (section c).
   - `company_equipment`: true → No equipment section (section g).
   - `cross_city_move`: true → Include handover method/date (section d).
   - `support_requested`: false → No relocation sections (section e).
   - `normally_remote`: true → Include access slot (section f).

2. **Write required sections**:
   - **Section a (Position & Start Date)**: Use `position` and `start_date` from reference.
   - **Section b (Contact Info)**: Use `contact_name` and `contact_email` from reference.
   - **Section d (Handover Method & Date)**: Use `handover_method` and `handover_date` from reference.
   - **Section f (Access Slot)**: Use `access_slot` from reference.

3. **Submit**:
   - Call `submit()` after all required sections are correctly added.

## Cautions
- Ensure sections are only added if they meet required conditions.
- Verify fields are correctly populated from work order reference data.
- Do not include sections for attributes that are false (e.g., no relocation sections if `support_requested` is false).
- Check for duplicates and ensure all required sections are included.