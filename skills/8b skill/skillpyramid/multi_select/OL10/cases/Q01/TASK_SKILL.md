# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by including required sections based on employee flags and reference data, then submit the completed letter.

## Possible Strategies
1. Evaluate employee flags to determine required sections
2. Extract field values from reference data
3. Use write_section tool for required sections
4. Submit the letter when all required sections are correctly included

## Retrieved Lessons
- Sections "a" (Position & Start Date) and "b" (Contact Name & Email) are always required (confirmed across multiple trajectories)
- No other sections are required when all flags are false (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment are all false)
- Must avoid including sections not mandated by the policy

## Execution Checklist
1. Verify all flags are false: 
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false
2. Write section "a" with fields:
   - position: "Project Analyst"
   - start_date: "2027-01-11"
3. Write section "b" with fields:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"
4. Call submit() after both sections are written

## Cautions
- Do not include sections not mandated by the policy (e.g., training, equipment, relocation sections)
- Ensure no duplicate sections are written
- Verify all fields match the reference data exactly
- Reserve one call to submit() after all required sections are written

Current observations and environment feedback always override this skill.