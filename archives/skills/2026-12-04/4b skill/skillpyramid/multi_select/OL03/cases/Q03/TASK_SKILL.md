# Onboarding Letter Section Generator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter with required sections based on employee attributes and work order flags, ensuring correct field values and section inclusion.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply section inclusion rules from the catalog
3. Identify required sections based on attribute combinations
4. Map required sections to their respective fields from the work order

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Determine required sections based on employee attributes and work order flags.
- **multi-select-ol03-r11**: Include sections a (position/start_date), b (contact_name/contact_email), and f (access_slot) when cross_city_move is true and support_requested is false.
- **multi-select-ol03-r19**: Include sections a, b, c, and e when cohort_training and support_requested are true.
- **multi-select-ol03-r08**: Include sections a, b, d when cross_city_move is true.
- **multi-select-ol03-r12**: Include sections a, b, e, and f based on support_requested and normally_remote flags.

## Execution Checklist
1. **Attribute Evaluation**:
   - Check cohort_training: false → section c not required
   - Check company_equipment: true → no direct impact on section inclusion
   - Check cross_city_move: false → section d not required
   - Check support_requested: false → section e not required
   - Check normally_remote: false → section f not required

2. **Section Inclusion**:
   - **Section a (Position/Start Date)**: Always required
   - **Section b (Contact Info)**: Always required
   - **Section c (Training)**: Not required (cohort_training is false)
   - **Section d (Handover)**: Not required (cross_city_move is false)
   - **Section e (Relocation)**: Not required (support_requested is false)
   - **Section f (Access Slot)**: Not required (normally_remote is false)

3. **Field Mapping**:
   - Section a: position = "Office Coordinator", start_date = "2027-01-25"
   - Section b: contact_name = "Robin Hale", contact_email = "robin.hale@example.org"

4. **Policy Enforcement**:
   - Include exactly the required sections (a and b)
   - Verify all fields match reference data
   - Exclude sections not mandated by attributes

## Cautions
- Ensure sections are not duplicated
- Field values must exactly match reference data
- Section inclusion depends solely on attribute combinations, not on employee requests
- Policy overrides attribute-based rules when conflicting
- Current observations and environment feedback always override this skill