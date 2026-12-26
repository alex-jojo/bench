# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A comprehensive framework for determining which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. **Evaluate Flags**: Check each attribute (e.g., support_requested, cross_city_move) to determine required sections.
2. **Apply Rules**:
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section c (Training)**: Required if `cohort_training` is true.
   - **Section d (Handover)**: Required if `cross_city_move` is true.
   - **Section e (Relocation)**: Required if `support_requested` or `cross_city_move` is true.
   - **Section f (Access Slot)**: Required if `normally_remote` is true.
   - **Section g (Benefits)**: Required if `support_requested` is true.
3. **Exclude Unneeded Sections**: Sections not required by flags (e.g., training if `cohort_training` is false) are omitted.
4. **Validate Sections**: Ensure no duplicates, correct fields, and alignment with the reference sheet.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Attribute-based section evaluation to ensure compliance with reference sheet values and historical task success criteria.

## Execution Checklist
- **Section a (Position/Start Date)**: Include "Design Assistant" and "2027-02-15".
- **Section b (Contact Info)**: Include "Sam Dale" and "sam.dale@example.org".
- **Section f (Access Slot)**: Include "2027-02-15 09:30 UTC".
- **Submit**: Call `submit()` after all required sections are correctly added.

## Cautions
- Ensure sections are only included if required by attributes.
- Avoid including sections not needed by any attribute.
- Verify all fields match the reference sheet's values.
- Once a section is incorrectly added, subsequent corrections earn zero credit.
- The final draft must contain exactly one copy of every required section with correct fields.