# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and company policies, ensuring compliance with fixed rules.

## Possible Strategies
1. Evaluate the five facts: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. Check each catalog entry against policy rules:
   - **Section 'd' (Equipment handover)** is required when `company_equipment` is true.
   - **Section 'e' (Relocation support)** is required if `support_requested` or `cross_city_move` is true.
   - **Section 'f' (Remote access)** is required if `normally_remote` is true.
   - **Section 'a' (Appointment)** is required by default for onboarding.
3. Select sections that apply based on the facts.

## Retrieved Lessons
- **Section 'd' (Equipment handover)** is required when `company_equipment` is true (confirmed by policy and observation).
- **Section 'e' (Relocation support)** is not required as `support_requested` and `cross_city_move` are both false.
- **Section 'f' (Remote access)** is not required as `normally_remote` is false.
- **Section 'a' (Appointment)** is required by default for onboarding.

## Execution Checklist
1. **Check `company_equipment`**: True → Add section 'd'.
2. **Check `support_requested`/`cross_city_move`**: Both false → Skip 'e'.
3. **Check `normally_remote`**: False → Skip 'f'.
4. **Default requirement**: Add section 'a' for onboarding.

## Cautions
- Do not assume requirements based on section names; strictly follow policy rules.
- Verify each section's applicability independently using the facts.
- Avoid adding sections not explicitly required by the policy or facts.

Current observations and environment feedback always override this skill.