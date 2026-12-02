# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven section selection and data population for onboarding letters based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags.

## Possible Strategies
1. **Flag Analysis**: Check each attribute against section requirements.
2. **Section Mapping**: 
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section d (Handover)**: Required due to cross_city_move = true.
   - **Section e (Relocation)**: Required due to cross_city_move = true.
   - **Section f (Access Slot)**: Required due to normally_remote = true.
3. **Data Extraction**: Use reference sheet values for included sections.
4. **Validation**: Ensure no duplicates, correct fields, and flag-driven inclusion.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Section selection based on attribute matching. Required sections are a, b, d, e, f.

## Execution Checklist
1. **Evaluate Flags**:
   - cohort_training = false → Section c not required.
   - cross_city_move = true → Sections d, e required.
   - support_requested = false → Section g not required.
   - normally_remote = true → Section f required.
2. **Map Reference Data**:
   - Section a: position = "Project Analyst", start_date = "2027-03-22"
   - Section b: contact_name = "Sam Dale", contact_email = "sam.dale@example.org"
   - Section d: handover_method = "courier delivery", handover_date = "2027-03-22"
   - Section e: relocation_contact = "Chris Lane", relocation_deadline = "2027-03-29"
   - Section f: access_slot = "2027-03-22 14:00 UTC"
3. **Generate write_section Calls**:
   - write_section("a", {"position": "Project Analyst", "start_date": "2027-03-22"})
   - write_section("b", {"contact_name": "Sam Dale", "contact_email": "sam.dale@example.org"})
   - write_section("d", {"handover_method": "courier delivery", "handover_date": "2027-03-22"})
   - write_section("e", {"relocation_contact": "Chris Lane", "relocation_deadline": "2027-03-29"})
   - write_section("f", {"access_slot": "2027-03-22 14:00 UTC"})
4. **Submit**:
   - submit()

## Cautions
- **Flag-Driven Inclusion**: Only include sections when their flags are true (e.g., cross_city_move = true for d and e).
- **Field Accuracy**: Ensure all fields match the reference sheet exactly (e.g., "Project Analyst" for position, "courier delivery" for handover_method).
- **No Duplicates**: Avoid adding sections not required by flags (e.g., c and g are excluded).
- **Policy Compliance**: Always follow the policy's rules for section inclusion and data mapping.
- **Reference Sheet Alignment**: Verify that all included sections use the exact values from the reference sheet.