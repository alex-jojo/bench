# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with the correct sections and field values based on employee attributes and reference data.

## Possible Strategies
1. Evaluate employee attributes (company_equipment, cross_city_move, normally_remote)
2. Apply section inclusion rules from policy and historical patterns
3. Write required sections with exact field values from reference data
4. Submit when all required sections are properly included

## Retrieved Lessons
- Always include sections a (position/start date) and b (contact details)
- Include section d (handover) when company_equipment is true
- Include section f (access slot) when normally_remote is true
- Exclude sections not triggered by attribute combinations
- Ensure no duplicate sections in the final draft

## Execution Checklist
1. Verify current profile: company_equipment=true, cross_city_move=true, normally_remote=true
2. Write section a (Position & Start Date) with position and start_date from reference
3. Write section b (Contact Details) with contact_name and contact_email from reference
4. Write section d (Handover) with handover_method and handover_date from reference
5. Write section f (Access Slot) with access_slot from reference
6. Confirm no duplicate sections in draft
7. Submit final letter

## Cautions
- Field values must exactly match reference data
- Do not include sections not triggered by attribute combinations
- Submit only after verifying all required sections are present
- Avoid duplicate sections which invalidate the letter

Current observations and environment feedback always override this skill.