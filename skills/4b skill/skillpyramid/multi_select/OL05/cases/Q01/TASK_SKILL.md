# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee attributes and company policy.

## Possible Strategies
Evaluate each section's dependency on the provided facts. Select sections that apply when their conditions are met or are universally required.

## Retrieved Lessons
- **multi-select-ol05-r19**: Provides framework for fact-based selection.
- **multi-select-ol05-r03**: Emphasizes onboarding relevance.
- **multi-select-ol05-r16**: Highlights conditional dependencies.

## Execution Checklist
1. **Check each section's dependency on the given facts**:
   - `cohort_training = false` → `c` (Training schedule) is not required.
   - `company_equipment = false` → `d` (Equipment handover) is not required.
   - `cross_city_move = false` → `e` (Relocation support) is not required.
   - `support_requested = false` → `e` (Relocation support) is not required.
   - `normally_remote = false` → `f` (Remote access) is not required.

2. **Select sections that apply based on fact values**:
   - `a` (Appointment): Required for new hires (confirmed by the employee starting on 2027-10-04 and the initial request to "prepare the welcome letter").
   - `b` (Onboarding contact): Required for new hires, as implied by the welcome letter preparation.

3. **Ensure all required sections are included**:
   - `a` and `b` are required based on the task's context and policy.

## Cautions
- Assume no section is required unless explicitly stated.
- Verify each section's policy against the provided facts.
- The policy does not explicitly require sections based on names, so rely on facts and context.