# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with mandatory and conditional sections based on employee attributes, using reference data for field values.

## Possible Strategies
1. Include mandatory sections A (Position/Start Date) and B (Contact Information) via always-required-sections
2. Add conditional Section D (Handover Details) when cross_city_move is true
3. Verify all fields match reference data exactly
4. Submit when all required sections are correctly included

## Retrieved Lessons
- From multi-select-ol12-r10: Include Section D when cross_city_move is true
- From multi-select-ol12-r14: Section D contains handover_method and handover_date
- From multi-select-ol12-r08: Mandatory sections must always be present

## Execution Checklist
1. Write Section A with position "Project Analyst" and start_date "2027-02-22"
2. Write Section B with contact_name "Robin Hale" and contact_email "robin.hale@example.org"
3. Write Section D with handover_method "desk pickup" and handover_date "2027-02-19"
4. Submit the draft after verifying all sections are correctly populated

## Cautions
- Do not include Section E (Relocation Support) as support_requested is false
- Ensure no duplicate sections are added
- Verify all field values match the reference data exactly
- Reserve one call for submission

Current observations and environment feedback always override this skill.