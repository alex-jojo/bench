# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes (normally_remote, cohort_training, etc.)

## Possible Strategies
1. Always include sections a (position/start date) and b (contact info)
2. Include section f (access slot) when normally_remote is true
3. Exclude sections related to relocation (e), equipment (d), and training (c) based on flag values
4. Verify field values directly from work_order.reference

## Retrieved Lessons
- Sections a and b are universally required (multi-select-ol12-r05, r04, r09)
- Section f is required when normally_remote is true (r04, r09)
- Relocation sections (e) are excluded when support_requested is false (r05, r11)
- Company equipment sections (d) are excluded when company_equipment is false (r05, r11)
- Benefit name section (y) is not required when unrelated to employee attributes (r05)

## Execution Checklist
1. Write section a with position and start_date from work_order.reference
2. Write section b with contact_name and contact_email from work_order.reference
3. Write section f with access_slot from work_order.reference (only when normally_remote is true)
4. Exclude sections c (training), d (equipment), e (relocation), and y (benefit) based on flag values:
   - cohort_training = false → exclude c
   - company_equipment = false → exclude d
   - support_requested = false → exclude e
   - benefit_name is present but unrelated to attributes → exclude y
5. Submit when all required sections are correctly included

## Cautions
- Duplicate sections or incorrect fields result in zero credit
- Section f must use the exact access_slot value from work_order.reference
- Always verify field values against work_order.reference
- Never include sections for which there is no policy requirement

Current observations and environment feedback always override this skill.