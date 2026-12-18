# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections for employees based on their attributes and company policy, ensuring compliance with the provided facts and policy rules.

## Possible Strategies
1. Always include mandatory sections based on policy requirements
2. Evaluate each section's dependency on the five employee attributes
3. Exclude sections that do not meet their conditional requirements

## Retrieved Lessons
- **Appointment scheduling (a)** is always required for onboarding (from appointment-scheduling)
- **Onboarding contact (b)** is always required for onboarding processes (from multi-select-ol01-r11)
- **Relocation support (e)** is excluded when support_requested is false (from multi-select-ol01-r14)
- **Training schedule (c)** is only required if cohort_training is true (from multi-select-ol01-r17)
- **Remote access (f)** is only required if normally_remote is true (from multi-select-ol01-r11)
- **Equipment handover (d)** is only required if company_equipment is true (from multi-select-ol01-r14)
- **Referral award (x)** and **Anniversary benefit (y)** are not required when no flags are active (from multi-select-ol01-r17)

## Execution Checklist
1. Add section **a (Appointment)** - Mandatory for all onboarding processes
2. Add section **b (Onboarding contact)** - Always required for onboarding
3. Verify no other sections are required since all flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) are false

## Cautions
- Do not assume sections are required based on their names alone
- Always verify conditional requirements against the five employee attributes
- The policy may require sections even when their names do not directly match the attributes

Current observations and environment feedback always override this skill.