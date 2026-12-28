# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes such as cross-city moves, relocation support, and equipment issuance.

## Possible Strategies
1. **Evaluate each section's dependency on provided facts** (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. **Prioritize sections tied to explicit facts** (e.g., cross_city_move = true, company_equipment = false).
3. **Avoid assumptions** based on section names; strictly follow policy guidelines.

## Retrieved Lessons
- **Appointment (a)**: Required for new hires (implied by cross_city_move = true).
- **Training schedule (c)**: Required for onboarding regardless of cohort_training = false.
- **Equipment handover (d)**: Not required when company_equipment = false.
- **Relocation support (e)**: Not required when support_requested = false.
- **Remote access (f)**: Not required when normally_remote = false.
- **Referral award (x)** and **Anniversary benefit (y)**: Not supported by facts.

## Execution Checklist
- **Check cross_city_move**: If true, consider relocation support (e) if policy requires it.
- **Check company_equipment**: If true, include equipment handover (d).
- **Check support_requested**: If true, include relocation support (e).
- **Check normally_remote**: If true, include remote access (f).
- **Exclude untested sections** (x, y) unless explicitly tied to facts.

## Cautions
- **Avoid including sections** without clear factual dependencies.
- **Do not assume** relocation support (e) is required for movers unless explicitly stated.
- **Strictly follow policy** guidelines: sections apply based on facts, not names.

Current observations and environment feedback always override this skill.