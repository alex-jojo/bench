# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) using conditional logic based on employee attributes and explicit policy rules

## Possible Strategies
1. Evaluate employee attributes against policy rules
2. Apply conditional logic to determine required sections
3. Add sections only when explicitly required by policy
4. Verify each selected section has clear policy justification

## Retrieved Lessons
- From `onboarding-section-selection-policy`: Sections must be selected based on policy rules, not section names or assumptions
- From `multi-select-ol10-r19`: Standard sections (a, b) are required for all onboarding workflows
- From `multi-select-ol10-r14`: Cross-city move (cross_city_move = true) may correlate with x and y, but this requires explicit policy confirmation

## Execution Checklist
1. Check if `cross_city_move` is true (employee moved from another city)
2. Check if `support_requested` is true (employee requested relocation support)
3. Check if `company_equipment` is true (company issues equipment)
4. Check if `cohort_training` is true (employee attends cohort training)
5. Check if `normally_remote` is true (employee works remotely)
6. Apply policy rules:
   - Always include `a` (Appointment) and `b` (Onboarding contact) for all onboarding workflows
   - Include `e` (Relocation support) only if `support_requested` is true
   - Include `d` (Equipment handover) only if `company_equipment` is true
   - Include `c` (Training schedule) only if `cohort_training` is true
   - Include `f` (Remote access) only if `normally_remote` is true
   - Do not include `x` (Referral award) or `y` (Anniversary benefit) unless explicitly required by policy

## Cautions
- Do not assume section requirements based on section names or common expectations
- Only add sections that have explicit policy justification
- Avoid adding sections for which no factual conditions are met
- Always verify against the exact policy mapping between facts and sections

Current observations and environment feedback always override this skill.