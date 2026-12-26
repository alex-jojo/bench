# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete onboarding letter by selecting required sections based on employee attributes, populating them with reference data, and submitting the final document.

## Possible Strategies
1. Identify required sections using attribute combinations (cohort_training, company_equipment)
2. Extract field values from reference data matching section requirements
3. Use write_section for each required section with correct field values
4. Submit when all required sections are properly included

## Retrieved Lessons
- **Always required sections**: 
  - Section A (Position & Start Date) - mandatory for all employees
  - Section B (Contact Details) - required when normally_remote is true
- **Conditional sections**:
  - Section C (Training) - required if cohort_training is true
  - Section D (Handover) - required if company_equipment is true
  - Section E (Relocation) - required if cross_city_move and support_requested are both true
  - Section F (Access Slot) - required if normally_remote is true

## Execution Checklist
1. **Verify attributes**: 
   - cohort_training: true
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. **Determine required sections**:
   - Always include: Section A (Position/Start Date), Section B (Contact Details)
   - Conditionally include: Section C (Training) due to cohort_training=true, Section D (Handover) due to company_equipment=true

3. **Extract field values**:
   - Section A: position="Project Analyst", start_date="2027-02-01"
   - Section B: contact_name="Alex Reed", contact_email="alex.reed@example.org"
   - Section C: training_session="TR-7317", training_date="2027-02-04"
   - Section D: handover_method="desk pickup", handover_date="2027-01-29"

4. **Execute actions**:
   - write_section("A", {"position": "Project Analyst", "start_date": "2027-02-01"})
   - write_section("B", {"contact_name": "Alex Reed", "contact_email": "alex.reed@example.org"})
   - write_section("C", {"training_session": "TR-7317", "training_date": "2027-02-04"})
   - write_section("D", {"handover_method": "desk pickup", "handover_date": "2027-01-29"})
   - submit()

## Cautions
- Ensure no duplicate sections are added
- Verify all fields match reference data exactly
- Do not include sections for attributes not explicitly triggered (e.g., cross_city_move=false)
- Reserve final submit() call until all required sections are correctly written
- Current observation shows normally_remote=false, so Section F is not required
- Cross-check section-field mappings against policy constraints