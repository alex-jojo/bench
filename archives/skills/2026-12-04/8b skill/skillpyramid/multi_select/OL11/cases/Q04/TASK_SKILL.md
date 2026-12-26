# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter by selecting required sections based on employee attributes and writing them with reference data fields.

## Possible Strategies
1. Analyze employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Determine required sections based on policy rules:
   - Always include sections a (position/start date) and b (contact info)
   - Include section c (training details) if cohort_training is true
   - Include section d (equipment) if company_equipment is true
   - Include section e (relocation) if cross_city_move and support_requested are both true
   - Include section f (access slot) if normally_remote is true
3. Write sections with correct field values from reference data
4. Submit the completed draft

## Retrieved Lessons
- Sections a and b are always required (multi-select-ol11-r01, multi-select-ol11-r13)
- Section c is required when cohort_training is true (multi-select-ol11-r13, multi-select-ol11-r17)
- Section d is required when company_equipment is true (multi-select-ol11-r17)
- Section e requires both cross_city_move and support_requested to be true (multi-select-ol11-r09)
- Section f is required when normally_remote is true (multi-select-ol11-r08)

## Execution Checklist
1. Check employee attributes: 
   - cohort_training: true
   - company_equipment: true
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Write required sections:
   - Section 'a' (Position & Start Date) with fields: position="Project Analyst", start_date="2027-02-01"
   - Section 'b' (Contact Info) with fields: contact_name="Alex Reed", contact_email="alex.reed@example.org"
   - Section 'c' (Training Details) with fields: training_session="TR-7317", training_date="2027-02-04"

3. Verify no extra sections are added (e.g., section d for equipment is not required here)

4. Call submit() when all required sections are correctly written

## Cautions
- Field values must exactly match reference data
- Section inclusion depends on specific attribute combinations
- Duplicate sections cause automatic failure
- Field errors after initial correct section writing result in failure
- The policy allows for sections not tied to attributes, but these are not required in this case

Current observations and environment feedback always override this skill.