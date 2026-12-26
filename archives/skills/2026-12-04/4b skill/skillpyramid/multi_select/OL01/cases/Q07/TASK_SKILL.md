# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections (e.g., contact info, handover details) are required based on employee attributes and work order flags, ensuring compliance with the fixed policy and reference data.

## Possible Strategies
1. **Evaluate cross_city_move flag**: Include handover details (section d) when true.
2. **Check support_requested status**: Include relocation sections (e) only if true.
3. **Verify other relevant attributes**: Include training (c) if cohort_training is true, benefits (g) if company_equipment is true.
4. **Apply section inclusion rules**: Include always-required sections (a, b) and attribute-driven sections (d, f, g) based on the reference sheet.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Attribute-based inclusion rules (e.g., cross_city_move → section d).
- **multi-select-ol01-r05**: Flag-driven section requirements (e.g., support_requested → relocation sections).
- **multi-select-ol01-r08**: Section inclusion criteria (e.g., normally_remote → access slot).

## Execution Checklist
1. **Check cross_city_move**: If true, include section d (handover method/date).
2. **Check support_requested**: If true, include section e (relocation contact/deadline).
3. **Check company_equipment**: If true, include section g (benefit name).
4. **Check normally_remote**: If true, include section f (access slot).
5. **Include always-required sections**: a (position/start date), b (contact info).
6. **Write sections**: Use `write_section(section, fields)` with exact fields from the reference.
7. **Submit**: Call `submit()` when all required sections are included with correct fields.

## Cautions
- Sections are included only if required by at least two attributes or explicitly provided in the reference.
- Verify field values match the reference exactly.
- Relocation sections (e) are required only when `support_requested` is true, even if `cross_city_move` is false.
- Benefits sections (g) are included only if `company_equipment` is true.
- Duplicates or missing fields invalidate the draft.
- Current observations and environment feedback always override this skill.