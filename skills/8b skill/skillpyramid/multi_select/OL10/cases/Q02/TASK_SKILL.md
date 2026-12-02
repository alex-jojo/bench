# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare and submit an onboarding letter by selecting required sections based on employee attributes and submitting the completed document with all necessary information.

## Possible Strategies
1. Analyze employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Determine required sections using catalog rules and attribute combinations
3. Write sections with exact field values from work order reference
4. Submit the completed letter with all required sections

## Retrieved Lessons
- Always include sections a (Position, Start Date) and b (Contact Name, Email) regardless of flags
- Section c (Training Session, Date) is conditionally required when cohort_training = true and support_requested = true
- Sections d (Handover Method, Date) and e (Relocation Contact, Deadline) are required when cross_city_move = true and support_requested = true
- Section f (Benefit Name) is required when company_equipment = true and normally_remote = true
- Avoid duplicate sections and ensure all fields match reference data exactly

## Execution Checklist
1. Check employee attributes from work_order.flags:
   - cohort_training: true
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Write required sections:
   - Section a (Position, Start Date) with values:
     - position: "Office Coordinator"
     - start_date: "2027-01-18"
   - Section b (Contact Name, Email) with values:
     - contact_name: "Casey Moss"
     - contact_email: "casey.moss@example.org"

3. Verify no other sections are required based on attribute combinations:
   - Since cross_city_move = false and support_requested = false, sections d/e are not needed
   - Since company_equipment = false and normally_remote = false, section f is not needed
   - Section c (training) is not required because support_requested = false

4. Submit the completed letter after confirming all required sections are included with correct fields

## Cautions
- Do not include sections not mandated by the attribute combinations
- Ensure field values exactly match reference data
- Avoid duplicate sections which invalidate the entire letter
- Submit only after verifying all required sections are present and correct
- The current profile (cohort_training = true) does not trigger section c requirements due to support_requested = false

Current observations and environment feedback always override this skill.