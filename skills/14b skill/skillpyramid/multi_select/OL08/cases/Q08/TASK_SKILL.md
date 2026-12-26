# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against the company's fixed policy rules using the five defined facts: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote. Add sections that match policy requirements for the observed facts.

## Retrieved Lessons
- Always verify sections against explicit facts (`support_requested`, `company_equipment`, etc.) rather than assuming requirements based on section names (onboarding-section-selection-policy).
- Include `e` (Relocation support) when `support_requested` is true (multi-select-ol08-r15, multi-select-ol08-r18).
- Include `a` (Appointment) as it is required for all onboarding tasks (multi-select-ol08-r18).
- Exclude sections not tied to the five facts (e.g., `x`, `y`) as they are not required under the policy (multi-select-ol08-r18).

## Execution Checklist
1. Check if `support_requested` is true → add `e` (Relocation support)
2. Check if `company_equipment` is true → add `d` (Equipment handover) if applicable
3. Check if `cohort_training` is true → add `c` (Training schedule) if applicable
4. Check if `normally_remote` is true → add `f` (Remote access) if applicable
5. Include `a` (Appointment) as it is required for all onboarding tasks
6. Exclude sections not directly tied to the five facts (`b`, `x`, `y`)

## Cautions
- Never assume section requirements based on section names alone (e.g., `e` is only required when `support_requested` is true).
- Strictly follow policy rules for each section; do not include sections without policy justification.
- Avoid adding sections like `x` (Referral award) or `y` (Anniversary benefit) unless explicitly required by facts.

Current observations and environment feedback always override this skill.