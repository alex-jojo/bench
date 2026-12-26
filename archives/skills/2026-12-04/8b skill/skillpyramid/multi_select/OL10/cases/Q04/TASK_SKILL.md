# Onboarding Letter Creation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee attributes and submitting the completed document.

## Possible Strategies
1. Always include sections a (Position/Start Date) and b (Contact Info)
2. Include section c (Training) if `cohort_training` is true
3. Include section f (Benefit) if `company_equipment` is true
4. Verify all fields match reference data exactly
5. Submit only when all required sections are correctly included

## Retrieved Lessons
- From multi-select-ol10-r16: Sections a and b are always required. Section c (training) may be required when `cohort_training` is true. Section f (benefit) may be required when `company_equipment` is true.
- From multi-select-ol10-r10: Section f (access slot/benefit name) is required when `company_equipment` is true.
- From multi-select-ol10-r19: Missing required sections (like equipment/benefit) leads to task failure. Duplicates of section a are invalid.

## Execution Checklist
1. Check flags: `cohort_training` = true, `company_equipment` = true, `cross_city_move` = false, `support_requested` = false, `normally_remote` = false
2. Write section a (Position/Start Date) using reference data:
   - Position: "Project Analyst"
   - Start Date: "2027-02-01"
3. Write section b (Contact Info) using reference data:
   - Contact Name: "Alex Reed"
   - Contact Email: "alex.reed@example.org"
4. Write section c (Training) using reference data:
   - Training Session: "TR-7317"
   - Training Date: "2027-02-04"
5. Write section f (Benefit) using reference data:
   - Access Slot: "2027-02-01 14:00 UTC"
   - Benefit Name: "book voucher"
6. Call submit() after all required sections are written

## Cautions
- Ensure no duplicate sections are written
- Verify all fields match reference data exactly
- Reserve submit() for final validation only
- Do not include sections based on untested conditions
- Avoid writing sections not required by the current attribute combination

Current observations and environment feedback always override this skill.