# Onboarding Section Selection for Remote Employees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees who usually work remotely based on company policy and factual conditions.

## Possible Strategies
1. Identify factual conditions from the work order
2. Map facts to catalog entries using policy rules
3. Add required sections incrementally using add_section
4. Submit final selection when all required IDs are included

## Retrieved Lessons
- Remote access (f) is required when normally_remote is true (from multi-select-ol09-r15)
- Appointment (a) is required for onboarding tasks like welcome letters (from multi-select-ol09-r15)
- Sections like e, x, y are not required when support_requested, cross_city_move, or company_equipment are false (from multi-select-ol09-r12)
- Equipment handover (d) is excluded when company_equipment is false (from multi-select-ol09-r17)
- Training schedule (c) is excluded when cohort_training is false (from multi-select-ol09-r17)

## Execution Checklist
1. Check if normally_remote is true → Add "f" (Remote access)
2. Check if onboarding letter preparation is required → Add "a" (Appointment)
3. Verify company_equipment is false → Exclude "d" (Equipment handover)
4. Confirm support_requested is false → Exclude "e" (Relocation support)
5. Confirm cohort_training is false → Exclude "c" (Training schedule)
6. Ensure no duplicate or irrelevant sections are added
7. Submit when draft contains exactly ["a", "f"]

## Cautions
- Never assume section requirements from names alone
- Strictly follow policy rules for each catalog entry
- Verify each catalog entry independently against facts
- Do not add sections without factual alignment (e.g., x, y)
- Avoid adding duplicate or irrelevant IDs

Current observations and environment feedback always override this skill.