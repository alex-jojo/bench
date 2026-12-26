# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for including onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data, ensuring compliance with policy and reference catalog requirements.

## Possible Strategies
1. **Evaluate attributes against catalog inclusion rules** to determine required sections.
2. **Map attributes to sections** using the policy's criteria:
   - **cohort_training = true** → include section `c` (training details).
   - **company_equipment = false** → exclude section `d` (company equipment).
   - **cross_city_move = false** → exclude section `d` (handover method).
   - **support_requested = false** → exclude section `e` (relocation details).
   - **normally_remote = false** → exclude section `f` (access slot).
3. **Include always-required sections** (a, b) regardless of attributes.
4. **Validate fields** from reference data for each included section.

## Retrieved Lessons
- **multi-select-ol04-r08**: Section `c` (training) is required when `cohort_training = true`.
- **multi-select-ol04-r14**: Section `a` (position & start date) and `b` (contact info) are always required.
- **multi-select-ol04-r10**: Section `e` (relocation) is required when `support_requested = true`, but excluded here.
- **multi-select-ol04-r17**: Section `d` (handover method) is excluded when `cross_city_move = false`.

## Execution Checklist
1. **Check cohort_training**: If true, include section `c` with fields `training_session` and `training_date`.
2. **Check company_equipment**: If false, exclude section `d`.
3. **Check cross_city_move**: If false, exclude section `d`.
4. **Check support_requested**: If false, exclude section `e`.
5. **Check normally_remote**: If false, exclude section `f`.
6. **Always include sections `a` and `b`** with fields from reference data.
7. **Verify field values** for each included section match reference data.

## Cautions
- **Avoid including sections not required by attributes** (e.g., `d`, `e`, `f`).
- **Ensure reference data fields are correctly mapped** to sections.
- **Do not include sections with ambiguous requirements** (e.g., `x` or `d`).
- **Current observations override policy rules** if conflicting.

Current observations and environment feedback always override this skill.