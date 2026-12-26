# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee facts and company policy rules.

## Possible Strategies
1. Map each catalog entry to the five defined facts using explicit policy rules.
2. Check each section independently against the facts without assuming name-based requirements.
3. Add sections incrementally using `add_section(section)` and submit when all required sections are selected.

## Retrieved Lessons
- From **multi-select-ol05-r20**: Explicitly map facts to sections (e.g., `a` for `cohort_training`, `d` for `company_equipment`).
- From **multi-select-ol05-r01**: Avoid assuming requirements based on section names (e.g., `c` is required for `cohort_training`, not just "training").
- From **multi-select-ol05-r03**: Verify each section against facts (e.g., `f` is not required when `normally_remote` is false).

## Execution Checklist
1. **Check `cohort_training`**:
   - If true, add **`a` (Appointment)** and **`c` (Training schedule)**.
2. **Check `company_equipment`**:
   - If true, add **`d` (Equipment handover)**.
3. **Check `support_requested`**:
   - If false, exclude **`e` (Relocation support)**.
4. **Check `normally_remote`**:
   - If false, exclude **`f` (Remote access)**.
5. **Exclude unrelated sections**:
   - Do not add **`x` (Referral award)** or **`y` (Anniversary benefit)** unless explicitly requested.
6. **Submit** when draft contains exactly the required sections.

## Cautions
- Never assume a section is required based on its name (e.g., "relocation support" does not automatically require section `e`).
- Ensure no duplicates or missing sections—task failure occurs with extra or missing IDs.
- Verify all section additions against the five facts and policy rules, not just intuitive assumptions.

Current observations and environment feedback always override this skill.