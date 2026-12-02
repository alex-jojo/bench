# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To prepare and submit the onboarding letter for an employee based on their attributes and the work order reference data.

## Possible Strategies
1. **Evaluate each catalog section against the five attributes** (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine inclusion.
2. **Map reference data fields** to section fields based on the attributes.
3. **Ensure all required sections** are included with correct values from the reference data.

## Retrieved Lessons
- **multi-select-ol07-r03**: Sections are included if attributes are true or reference data fields are present.
- **multi-select-ol07-r15**: Cross-city move and remote work trigger specific sections.
- **multi-select-ol07-r11**: Sections are conditionally required based on attributes.

## Execution Checklist
1. **Identify required sections**:
   - **Section a** (position/start date): Always required.
   - **Section b** (contact info): Always required.
   - **Section c** (training): Required if cohort_training is true.
   - **Section d** (handover method/date): Required if company_equipment is true.
   - **Section e** (relocation): Required if cross_city_move and support_requested are true.
   - **Section f** (access slot): Required if normally_remote is true.

2. **Map reference data fields** to sections:
   - **Section a**: position = "Project Analyst", start_date = "2027-03-29"
   - **Section b**: contact_name = "Robin Hale", contact_email = "robin.hale@example.org"
   - **Section c**: training_session = "TR-6964", training_date = "2027-03-30"
   - **Section d**: handover_method = "courier delivery", handover_date = "2027-03-29"
   - **Section e**: relocation_contact = "Jo Vale", relocation_deadline = "2027-04-05"
   - **Section f**: access_slot = "2027-03-29 14:00 UTC"

3. **Call write_section** for each required section with the correct fields.
4. **Submit** the draft once all sections are correctly included.

## Cautions
- Ensure no sections are added that don't apply.
- Verify field values match the reference data exactly.
- Avoid duplicates.
- Current observations and environment feedback always override this skill.