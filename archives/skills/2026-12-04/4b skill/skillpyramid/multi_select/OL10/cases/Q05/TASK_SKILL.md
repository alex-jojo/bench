# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes and work order flags, ensuring compliance with reference sheet values and historical task success criteria.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Include sections required by up to two attributes.
3. Use reference sheet values for all sections, even if they don't apply.
4. Call write_section for required sections with correct fields from the work order.
5. Submit once all required sections are correctly added.

## Retrieved Lessons
- Policy-driven section inclusion based on employee attributes.
- Reference sheet values must be used for all sections, even if not required.
- Historical task success depends on correct section inclusion and field values.

## Execution Checklist
- Check cohort_training flag (true) → include Training Section.
- Check normally_remote flag (true) → include Remote Work Section.
- Check cross_city_move (false) and support_requested (false) → exclude Relocation Support Section.
- Check company_equipment (false) → exclude Company Equipment Section.
- Use reference sheet values for required sections.

## Cautions
- Only include sections required by up to two attributes.
- Ensure all fields in required sections match reference sheet values.
- Submit only when all required sections are correctly added.
- Current observations and environment feedback always override this skill.