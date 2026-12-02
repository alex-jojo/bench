# Onboarding Letter Section Selection for OL08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and populate required onboarding letter sections based on employee attributes and work order flags, ensuring all fields match reference data exactly.

## Possible Strategies
1. Evaluate attributes to identify required sections
2. Map attributes to section fields
3. Populate sections with reference data
4. Call write_section for each required section
5. Submit once all sections are correctly added

## Retrieved Lessons
- **multi-select-ol08-r05**: Attribute-based section inclusion (cohort_training, cross_city_move, normally_remote)
- **multi-select-ol08-r18**: Work order flags determine section inclusion (company_equipment, support_requested)
- **multi-select-ol08-r09**: Cross-city move triggers relocation section (e)
- **multi-select-ol08-r20**: Always-required sections (a, b) and attribute-driven sections (c, d, e, f)

## Execution Checklist
1. **Attribute Evaluation**:
   - cohort_training: true → include section c (training)
   - cross_city_move: true → include section e (relocation)
   - normally_remote: true → include section f (access slot)
   - company_equipment: true → include section d (handover)
   - always-required sections a (position/start date) and b (contact info)

2. **Section Population**:
   - Section a: position = "Project Analyst", start_date = "2027-03-29"
   - Section b: contact_name = "Robin Hale", contact_email = "robin.hale@example.org"
   - Section c: training_session = "TR-6964", training_date = "2027-03-30"
   - Section d: handover_method = "courier delivery", handover_date = "2027-03-29"
   - Section e: relocation_contact = "Jo Vale", relocation_deadline = "2027-04-05"
   - Section f: access_slot = "2027-03-29 14:00 UTC"

3. **Tool Calls**:
   - write_section("a", {"position": "Project Analyst", "start_date": "2027-03-29"})
   - write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})
   - write_section("c", {"training_session": "TR-6964", "training_date": "2027-03-30"})
   - write_section("d", {"handover_method": "courier delivery", "handover_date": "2027-03-29"})
   - write_section("e", {"relocation_contact": "Jo Vale", "relocation_deadline": "2027-04-05"})
   - write_section("f", {"access_slot": "2027-03-29 14:00 UTC"})

4. **Submission**:
   - submit()

## Cautions
- Ensure all fields match reference data exactly
- Avoid duplicate sections or missing required sections
- Do not include sections not required by attributes or always-required rules
- Field value errors result in zero credit, even if sections are correctly included
- Submit only once after all sections are properly added