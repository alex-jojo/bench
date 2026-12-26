# Onboarding Section Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional selection of onboarding sections (a-y) based on employee attributes and explicit policy rules

## Possible Strategies
Evaluate each catalog entry against policy rules using employee attributes:
1. Check if any policy rule explicitly links an attribute to a section
2. Add sections only when policy conditions are met
3. Verify against multiple retrieved skill patterns for consistency

## Retrieved Lessons
- From multi-select-ol10-r04: Training Schedule (c) is required when cohort_training is true
- From onboarding-section-selection-policy: Sections must be selected based on policy rules, not section names
- From multi-select-ol10-r06: Equipment handover (d) is required when company_equipment is true
- From multi-select-ol10-r11: Remote Access (f) is required when normally_remote is true

## Execution Checklist
1. Verify cohort_training status (true in this case)
2. Check if Training Schedule (c) is required by policy (yes, when cohort_training is true)
3. Confirm no other attributes (company_equipment, cross_city_move, support_requested, normally_remote) trigger additional sections
4. Add section c to draft using add_section("c")
5. Submit when draft contains exactly one required ID

## Cautions
- Do not assume sections are required based on names (e.g., "Appointment" for start dates)
- Only add sections with explicit policy justification
- Avoid adding sections like d, e, x, y without supporting facts
- Ensure no duplicate entries in draft

Current observations and environment feedback always override this skill.