# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and flags, ensuring compliance with policy constraints and reference data.

## Possible Strategies
1. **Attribute Evaluation**: Assess each employee attribute (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine section inclusion criteria.
2. **Section Inclusion Rules**:
   - **Always Required**: position/start_date (a), contact_name/contact_email (b)
   - **Conditional Inclusion**:
     - training (c) when cohort_training = true
     - relocation (e) when support_requested = true
     - access_slot (f) when normally_remote = true
   - **Exclusion**: relocation (e) when cross_city_move = false and support_requested = false

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Attribute-based selection of sections.
- **multi-select-ol03-r19**: Attribute-driven section inclusion rules.
- **multi-select-ol03-r11**: Attribute-specific section rules.

## Execution Checklist
1. **Evaluate Attributes**:
   - cohort_training: true → include section c (training)
   - company_equipment: true → no specific rule, but not required in this case
   - cross_city_move: true → include section e (relocation) if support_requested is true
   - support_requested: true → include section e (relocation)
   - normally_remote: true → include section f (access slot)

2. **Write Sections**:
   - **Section a**: position = "Project Analyst", start_date = "2027-03-29"
   - **Section b**: contact_name = "Robin Hale", contact_email = "robin.hale@example.org"
   - **Section c**: training_session = "TR-6964", training_date = "2027-03-30"
   - **Section e**: relocation_contact = "Jo Vale", relocation_deadline = "2027-04-05"
   - **Section f**: access_slot = "2027-03-29 14:00 UTC"

3. **Submit**: Call submit() after all required sections are written once with correct fields.

## Cautions
- Ensure no duplicate sections (same ID with identical fields).
- Verify all section fields match reference data.
- Section inclusion depends solely on attribute combinations, not on employee requests.
- Policy overrides attribute-based rules when conflicting.
- Avoid including sections not mandated by attributes.