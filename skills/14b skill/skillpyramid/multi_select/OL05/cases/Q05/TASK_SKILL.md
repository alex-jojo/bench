# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters based on company policy, employee attributes, and reference data fields

## Possible Strategies
1. Identify always-required sections (a, b, d, f) based on historical success
2. Evaluate conditional sections (c, e, y) using flag values and reference data presence
3. Exclude sections when flags indicate no need (e.g., support_requested=false excludes relocation sections)
4. Validate field values strictly from work_order reference data

## Retrieved Lessons
- Always include sections a (position/start date), b (contact info), d (handover method/date), and f (access slot) as they were rewarded in successful attempts (R03, R07, R13)
- Include section c (training details) when training_session and training_date are present in reference data (R08)
- Exclude section e (relocation) when support_requested is false (R03)
- Exclude section y (benefit name) when no other attributes explicitly trigger it (R13)

## Execution Checklist
1. Write section a with position and start_date from reference
2. Write section b with contact_name and contact_email
3. Write section c with training_session and training_date if present
4. Write section d with handover_method and handover_date
5. Write section f with access_slot
6. Exclude sections e (relocation) and y (benefit) based on flag values
7. Verify all fields are copied exactly from work_order reference
8. Submit when all required sections are correctly included

## Cautions
- Never include duplicate sections (each section must be written exactly once)
- Strictly use field values from work_order reference data
- Exclude conditional sections when their triggering flags are false
- Do not assume flag-driven inclusion without explicit reference data
- Verify section inclusion rules against multiple historical examples

Current observations and environment feedback always override this skill.