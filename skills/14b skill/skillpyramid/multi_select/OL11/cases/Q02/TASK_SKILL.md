# Onboarding Section Policy Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select onboarding sections based on five employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules, combining both abstract schema design and concrete implementation logic while preserving lower-level skill independence.

## Possible Strategies
Evaluate each catalog entry against the five facts using explicit policy rules, checking for conditional dependencies on one or two facts. Apply conditional logic to determine required sections based on the provided policy constraints.

## Retrieved Lessons
- **onboarding-section-policy-logic** (evaluates attributes against policy rules): Sections are determined by facts, not names. Avoid assumptions based on section names.
- **multi-select-ol11-r01** (provisional selection logic for cohort training): Include "Relocation support" (e) if `support_requested` is true. Include "Remote access" (f) if `normally_remote` is true. Exclude "Training schedule" (c) if `cohort_training` is false.
- **multi-select-ol11-r03** (conditional dependency checks): "Training schedule" (c) is required when `cohort_training` is true. "Equipment handover" (d) is excluded when `company_equipment` is false. "Relocation support" (e) is excluded when `support_requested` is false.

## Execution Checklist
1. **Parse employee attributes** from work_order.flags:
   - `cohort_training` (true)
   - `company_equipment` (false)
   - `cross_city_move` (false)
   - `support_requested` (false)
   - `normally_remote` (false)

2. **Cross-reference each catalog entry** with policy rules:
   - **Training schedule (c)**: Required when `cohort_training` is true.
   - **Relocation support (e)**: Required only if `support_requested` is true (not applicable here).
   - **Remote access (f)**: Required only if `normally_remote` is true (not applicable here).
   - **Equipment handover (d)**: Required only if `company_equipment` is true (not applicable here).
   - **Appointment (a)** and **Onboarding contact (b)**: No explicit policy rules link them to the provided facts; do not assume they are required.
   - **Referral award (x)** and **Anniversary benefit (y)**: No evidence from the request justifies their inclusion.

3. **Apply conditional logic**:
   - Include **c** (Training schedule) because `cohort_training` is true.
   - Exclude all other sections due to false conditions or lack of policy justification.

4. **Add sections one at a time** using `add_section()`:
   - Add **c** (Training schedule).

5. **Submit** the completed draft using `submit()` when all required sections are included.

## Cautions
- Do not assume section requirements based solely on name matching; must follow explicit policy rules.
- Avoid adding sections that depend on unverified facts (e.g., `a`, `b`, `x`, `y` here).
- Ensure no duplicates in the draft. Each required section must be added exactly once.

Current observations and environment feedback always override this skill.