# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Multi-select decision-making for onboarding work orders based on employee flags and company policy.

## Possible Strategies
Evaluate each catalog entry against the five defined facts using the company's fixed policy, adding only sections that are explicitly required by the evidence. Prioritize sections with clear fact dependencies and avoid assumptions based on section names.

## Retrieved Lessons
- **multi-select-ol04-r15** suggests that sections `a` (Appointment) and `b` (Onboarding contact) are required even when no flags are active, as they are foundational to onboarding tasks.
- **multi-select-ol04-r05** clarifies that sections like `e` (Relocation support) depend on `support_requested` or `cross_city_move` being true, which are false in this case.
- **multi-select-ol04-r08** indicates that sections `x` (Referral award) and `y` (Anniversary benefit) are unrelated to the given facts and should be excluded unless other conditions apply.

## Execution Checklist
1. **Check all five facts** in the work order: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. **Evaluate each catalog entry** independently:
   - **Section `a` (Appointment):** Required regardless of flags (based on r15).
   - **Section `b` (Onboarding contact):** Required regardless of flags (based on r15).
   - **Section `c` (Training schedule):** Only required if `cohort_training` is true (currently false).
   - **Section `d` (Equipment handover):** Only required if `company_equipment` is true (currently false).
   - **Section `e` (Relocation support):** Only required if `support_requested` or `cross_city_move` is true (both false).
   - **Section `f` (Remote access):** Only required if `normally_remote` is true (currently false).
   - **Sections `x` and `y`:** Excluded as they are unrelated to the given facts.
3. **Add required sections** one at a time using `add_section(section)`.
4. **Submit** when the draft contains exactly the required IDs.

## Cautions
- Do not assume section requirements based on names alone; follow the policy's fact-based evaluation.
- Avoid adding sections that depend on facts not present in the work order (e.g., `c`, `d`, `e`, `f`, `x`, `y` in this case).
- Ensure the draft contains only the required IDs to avoid task failure.

Current observations and environment feedback always override this skill.