# Onboarding Letter Section Inclusion and Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the onboarding letter by including required sections based on employee attributes and reference data.

## Possible Strategies
1. Identify required sections using the policy and reference data.
2. Use the `write_section` tool to include sections with correct fields.
3. Submit the draft once all required sections are correctly included.

## Retrieved Lessons
- Always include sections a (position/start_date) and b (contact info).
- Include section c (training session) if `cohort_training` is true.
- Exclude sections related to `cross_city_move` (false), `support_requested` (false), and `normally_remote` (false).
- Do not include sections not explicitly required by attributes or reference data.

## Execution Checklist
1. Check `cohort_training` (true) → include section c (training session).
2. Check `company_equipment` (true) → no section g (equipment details) in reference data.
3. Check `cross_city_move` (false) → exclude sections d (handover) and e (relocation).
4. Check `support_requested` (false) → exclude section e (relocation).
5. Check `normally_remote` (false) → exclude section f (access slot).
6. Include sections a (position/start_date) and b (contact info) as always required.
7. Use reference data for fields in included sections.
8. Call `submit()` after all required sections are correctly included.

## Cautions
- Only include sections explicitly required by attributes or reference data.
- Ensure no duplicate sections or unneeded sections.
- Verify field values match reference data.
- Current observations and environment feedback always override this skill.