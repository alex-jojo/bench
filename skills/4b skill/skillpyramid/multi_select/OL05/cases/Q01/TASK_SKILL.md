# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections of an onboarding letter to include based on employee attributes and work order flags, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. Evaluate the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to identify required sections.
2. Include always-required sections (position/start_date, contact info) and conditional sections based on attribute values.
3. Use reference data to populate fields in included sections.

## Retrieved Lessons
- Always-required sections (a, b) are included regardless of attributes.
- Conditional sections are included only if their corresponding attributes are true.
- Sections are excluded if attributes are false, even if reference data exists.
- Field values must match reference data for included sections.

## Execution Checklist
1. Check if `cohort_training` is true → Include training section (c) if true.
2. Check if `company_equipment` is true → Include equipment details (g) if true.
3. Check if `cross_city_move` is true → Include handover method/date (d) and relocation contact/deadline (e) if true.
4. Check if `support_requested` is true → Include relocation contact/deadline (e) if true.
5. Check if `normally_remote` is true → Include access slot (f) if true.
6. Always include sections a (position/start_date) and b (contact info).
7. Verify that all included sections have correct field values from the reference data.
8. Ensure no duplicate sections and that all required sections are included.

## Cautions
- Only include sections explicitly required by the attributes.
- Field values must match reference data even if sections are not required.
- The policy is fixed but may have unresolved cases where section inclusion depends on untested factors.
- Current observations and environment feedback always override this skill.