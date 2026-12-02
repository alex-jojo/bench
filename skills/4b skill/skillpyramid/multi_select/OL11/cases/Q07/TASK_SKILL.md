# Onboarding Letter Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are included with correct field values.

## Possible Strategies
1. **Evaluate cross_city_move flag**: If true, include the relocation section (e) with relocation_contact and relocation_deadline.
2. **Check normally_remote flag**: If false, include the access_slot section (f) with access_slot field.
3. **Always include foundational sections**: Sections a (position/start date) and b (contact info) are always required.
4. **Verify other attributes**: Check cohort_training, company_equipment, and support_requested flags to determine if additional sections are required.

## Retrieved Lessons
- **Cross-City Move (true)**: Relocation section (e) is required even if support_requested is false.
- **Normally Remote (false)**: Access slot section (f) is required.
- **Always Required**: Sections a and b are consistently included regardless of attributes.
- **Section Exclusions**: Sections d (handover) and g (benefits) are excluded when not explicitly required by attributes.

## Execution Checklist
- **Section a (Position & Start Date)**: Include with position and start_date from reference.
- **Section b (Contact Info)**: Include with contact_name and contact_email from reference.
- **Section e (Relocation Details)**: Include with relocation_contact and relocation_deadline from reference.
- **Section f (Access Slot)**: Include with access_slot from reference.
- **Verify Field Values**: Ensure all fields match the work order's reference data exactly.
- **Avoid Duplicates**: Only include each section once, as duplicates result in submission failure.

## Cautions
- **Attribute Dependencies**: Cross_city_move is the primary driver for including section e, even if support_requested is false.
- **Field Accuracy**: Ensure all field values are taken directly from the work order's reference data.
- **Policy Compliance**: Only include sections that match the fixed inclusion rules (always required, conditional required, or excluded).
- **Submission Timing**: Call submit only after all required sections are correctly included without duplicates.