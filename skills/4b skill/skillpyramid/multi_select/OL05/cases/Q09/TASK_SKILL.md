# Onboarding Sections for Cross-City Move with Relocation Support

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for an employee moving between cities and requesting relocation support, based on the provided facts and policy.

## Possible Strategies
1. **Check cross_city_move and support_requested flags** to determine applicable sections.
2. **Map flags to sections**: 
   - `cross_city_move = true` → require `b` (Onboarding contact).
   - `support_requested = true` → require `e` (Relocation support).
3. **Verify against policy** to ensure sections are required by explicit rules, not just names.

## Retrieved Lessons
- **Relocation support (e)** is required when `support_requested` is true, even if `cross_city_move` is true but `company_equipment` is false.
- **Onboarding contact (b)** is required for cross-city moves, regardless of other factors.
- **Appointment (a)** is not explicitly required by the policy in this scenario, despite the employee being new.

## Execution Checklist
- **Check `cross_city_move`**: If true, add `b` (Onboarding contact).
- **Check `support_requested`**: If true, add `e` (Relocation support).
- **Check `normally_remote`**: If false, do not add `f` (Remote access).
- **Check `company_equipment`**: If false, do not add `d` (Equipment handover) unless policy explicitly mandates it.

## Cautions
- Do not assume sections are required based on names alone. Verify against explicit policy links.
- If `cohort_training` is false, do not add `c` (Training schedule) unless policy explicitly mandates it.
- If `normally_remote` is true, `f` (Remote access) may be required, but this is not explicitly supported by the current facts.

Current observations and environment feedback always override this skill.