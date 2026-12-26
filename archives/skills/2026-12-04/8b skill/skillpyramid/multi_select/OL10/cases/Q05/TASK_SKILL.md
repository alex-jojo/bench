# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and writing them with correct fields from the reference data.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Extract field values from reference data for each required section
3. Write sections using write_section tool with correct field values
4. Submit the completed letter when all required sections are properly written

## Retrieved Lessons
- Sections a (position/start_date) and b (contact_name/email) are always required
- Section f (access_slot) is required when normally_remote is true
- Sections c (training), d (handover), e (relocation), and g (benefit) are conditionally required based on other attributes
- Avoid duplications and ensure all required sections are included

## Execution Checklist
1. Verify employee attributes: 
   - cohort_training: true
   - normally_remote: true
   - cross_city_move: false
   - support_requested: false
   - company_equipment: false

2. Write required sections:
   - Section a (Position & Start Date):
     - position: "Design Assistant"
     - start_date: "2027-02-08"
   - Section b (Contact Information):
     - contact_name: "Casey Moss"
     - contact_email: "casey.moss@example.org"
   - Section f (Access Slot):
     - access_slot: "2027-02-08 11:00 UTC"

3. Confirm all required sections are included without duplication
4. Call submit() when all sections are properly written

## Cautions
- Ensure sections are not duplicated or omitted based on attribute combinations
- Verify field values match reference data exactly
- Reserve submit() call until all required sections are properly written
- Do not include sections c, d, e, or g as they are not required with current attributes

Current observations and environment feedback always override this skill.