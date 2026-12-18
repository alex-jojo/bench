# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and support requests while ensuring mandatory sections are included.

## Possible Strategies
1. Add mandatory appointment section (a) via reused skill
2. Check conditional requirements based on employee attributes
3. Verify all additions against policy constraints

## Retrieved Lessons
- Mandatory appointment (a) is always required
- Training schedule (c) is required when support_requested is true
- Relocation support (e) requires both support_requested and cross_city_move to be true
- Equipment handover (d) is required when company_equipment is true
- Remote access (f) is required when normally_remote is true
- Referral award (x) and Anniversary benefit (y) are not required in this scenario

## Execution Checklist
1. Add section "a" (Appointment) - Mandatory
2. Add section "c" (Training schedule) - Required when support_requested is true
3. Verify no other sections are required based on false attributes

## Cautions
- Do not add sections based on assumptions beyond given facts
- Ensure no untested sections (x, y) are included
- Mandatory section "a" must be included before evaluating conditional sections

Current observations and environment feedback always override this skill.