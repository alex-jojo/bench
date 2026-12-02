# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring correct field values are used.

## Possible Strategies
1. **Check cohort_training flag**: Include section c (training session and date) if true.
2. **Check company_equipment flag**: Include section d (handover method and date) if true.
3. **Check cross_city_move and support_requested flags**: Include section e (relocation details) if cross_city_move is true and support_requested is true.
4. **Check normally_remote flag**: Include section f (access slot) if normally_remote is true.
5. **Always required sections**: Include sections a (position/start date) and b (contact info) regardless of attributes.

## Retrieved Lessons
- **multi-select-ol07-r03**: Include section d (handover method) when company_equipment is true.
- **multi-select-ol07-r15**: Include section c (training) when cohort_training is true.
- **multi-select-ol07-r06**: Include section a and b always.

## Execution Checklist
1. **Section a (Position & Start Date)**:
   - Check if always required.
   - Use reference values: position "Project Analyst", start_date "2027-02-01".
   - Call `write_section("a", {position: "Project Analyst", start_date: "2027-02-01"})`.

2. **Section b (Contact Info)**:
   - Check if always required.
   - Use reference values: contact_name "Alex Reed", contact_email "alex.reed@example.org".
   - Call `write_section("b", {contact_name: "Alex Reed", contact_email: "alex.reed@example.org"})`.

3. **Section c (Training)**:
   - Check if cohort_training is true.
   - Use reference values: training_session "TR-7317", training_date "2027-02-04".
   - Call `write_section("c", {training_session: "TR-7317", training_date: "2027-02-04"})`.

4. **Section d (Handover Method)**:
   - Check if company_equipment is true.
   - Use reference values: handover_method "desk pickup", handover_date "2027-01-29".
   - Call `write_section("d", {handover_method: "desk pickup", handover_date: "2027-01-29"})`.

5. **Section e (Relocation)**:
   - Check if cross_city_move is true and support_requested is true.
   - In this case, cross_city_move is false, so skip.

6. **Section f (Access Slot)**:
   - Check if normally_remote is true.
   - In this case, normally_remote is false, so skip.

## Cautions
- Only include sections required by up to two attributes.
- Verify field values against the reference sheet.
- Avoid duplicates or missing sections.
- If a section is excluded, ensure no fields are incorrectly added.
- Submit only after all required sections are correctly included.