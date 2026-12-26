# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections for new hires based on employee facts (company_equipment, cross_city_move, normally_remote) and company policy.

## Possible Strategies
Use rule engine to evaluate each catalog entry against the five employee facts and policy constraints. Add sections one at a time using add_section, then submit when complete.

## Retrieved Lessons
- multi-select-ol03-r03: Equipment handover (d) is required if company_equipment = true
- multi-select-ol03-r04: Cross-city relocation with support request logic (not applicable here)
- multi-select-ol03-r07: Onboarding contact (b) is always included for new hires

## Execution Checklist
1. Confirm company_equipment = true → Add section d (Equipment handover)
2. Confirm cross_city_move = true but support_requested = false → No relocation support (e) required
3. Confirm normally_remote = true but policy does not explicitly tie to remote access (f) → No remote access required
4. Always include onboarding contact (b) as per multi-select-ol03-r07

## Cautions
- Do not assume sections based on names alone (e.g., "relocation" in section e)
- Policy may require sections not directly matching fact names
- Verify each section independently against facts

Current observations and environment feedback always override this skill.