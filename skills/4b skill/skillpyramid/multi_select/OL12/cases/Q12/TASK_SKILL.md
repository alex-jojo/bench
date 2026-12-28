# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct section IDs for an onboarding work order based on employee profile facts.

## Possible Strategies
1. Check each catalog entry against the five facts.
2. Apply sections that depend on true facts.
3. Avoid sections not directly linked to the facts.

## Retrieved Lessons
- Sections related to cohort training (c), company equipment (d), cross city move (e), and normally remote (f) are required.
- Relocation support (e) is required due to cross city move and support requested.
- Training schedule (c) is required due to cohort training.

## Execution Checklist
- Check if cohort_training is true → select c (Training schedule)
- Check if company_equipment is true → select d (Equipment handover)
- Check if cross_city_move is true and support_requested is true → select e (Relocation support)
- Check if normally_remote is true → select f (Remote access)

## Cautions
- Do not assume sections are required based on option names alone.
- Only select sections that directly depend on true facts.
- Verify each section's policy requirements before selection.