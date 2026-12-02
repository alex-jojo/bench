# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Guides the inclusion of onboarding letter sections based on employee attributes, ensuring sections are added only when required by policy or explicit attributes.

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section d (handover) when support_requested is true
3. Include section e (relocation) when cross_city_move is true and support_requested is true
4. Include section c (training) when cohort_training is true
5. Include section f (access slot) when normally_remote is true

## Retrieved Lessons
- **attribute-based-onboarding-section-inclusion-policy**: Policy prioritizes attribute-based inclusion over optional sections
- **multi-select-ol09-r17**: Cross-city move and support requested mandate relocation details (section e)
- **multi-select-ol09-r01**: Support requested requires handover details (section d)
- **multi-select-ol09-r07**: Cohort training requires training session details (section c)
- **multi-select-ol09-r15**: Always include position and contact info (sections a and b)

## Execution Checklist
1. **Section a (Position & Start Date)**: Always required. Fields: position="Design Assistant", start_date="2027-03-15"
2. **Section b (Contact Details)**: Always required. Fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"
3. **Section c (Training Session)**: Required when cohort_training is true. Fields: training_session="TR-5693", training_date="2027-03-18"
4. **Section d (Handover Details)**: Required when support_requested is true. Fields: handover_method="courier delivery", handover_date="2027-03-15"
5. **Section e (Relocation Details)**: Required when cross_city_move and support_requested are true. Fields: relocation_contact="Jo Vale", relocation_deadline="2027-03-22"

## Cautions
- Only include sections explicitly required by attributes or policy
- Verify all field values match reference data
- Do not include sections for attributes that are false (e.g., normally_remote is false, so section f is not required)
- Section g (benefits) is not required in this case as no attribute directly ties to it
- Always check that sections are included exactly once with correct field values
- The access slot (section f) is not required when normally_remote is false