# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and company policies, then submit the completed letter.

## Possible Strategies
1. Analyze employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Determine required sections using policy rules:
   - Always include sections a (position/start date) and b (contact details)
   - Include section d (handover details) if company_equipment is true
3. Write sections with correct field values from reference data
4. Submit the completed letter with all required sections

## Retrieved Lessons
- Sections a and b are always required (position/start date, contact details)
- Section d (handover details) is required when company_equipment is true
- Sections c (training), e (relocation), and f (access slot) are conditionally required based on other attributes
- Incorrect section inclusion or field values will cause failure
- Duplicate sections result in task failure

## Execution Checklist
1. Verify employee attributes from work_order.flags:
   - company_equipment: true
   - cohort_training: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Write required sections:
   - Section a (Position & Start Date):
     - Fields: position, start_date
   - Section b (Contact Details):
     - Fields: contact_name, contact_email
   - Section d (Handover Details):
     - Fields: handover_method, handover_date

3. Confirm no unneeded sections are included (e.g., section e requires support_requested: true)

4. Call submit() after writing all required sections

Current observations and environment feedback always override this skill.