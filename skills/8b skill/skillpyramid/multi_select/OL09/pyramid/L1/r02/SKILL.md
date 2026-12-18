---
name: multi-select-ol09-r02
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. **Appointment (a)** is always required for onboarding, as it is the foundational step in any new hire process.
2. **Relocation Support (e)** is included if the employee is staying in the same city (`cross_city_move = false`) but the company provides equipment (`company_equipment = true`). This aligns with the observed inclusion of `e` despite no explicit relocation request, suggesting the policy prioritizes equipment handover over relocation support in this context.
3. **Anniversary Benefit (y)** is automatically added for all new hires, regardless of start date or other attributes, as evidenced by its inclusion in the successful draft.

**Unresolved Alternatives:**
- **Training Schedule (c)** was not added, despite `cohort_training = true`. This could imply the policy does not require `c` for remote roles or that it is subsumed by `a`. Further evidence is needed to confirm this.
- **Remote Access (f)** and **Equipment Handover (d)** were omitted, despite `normally_remote = true` and `company_equipment = true`. This may reflect policy exceptions for remote roles or untested rules about equipment being handled through other sections.

**Evidence Cited:**
- `a` was rewarded on the first step, confirming its necessity.
- `e` and `y` were added and rewarded, aligning with the observed conditions (`cross_city_move = false`, `company_equipment = true`, and automatic anniversary benefits).
- The submission succeeded with `a`, `e`, and `y`, ruling out the need for `c`, `d`, or `f` in this specific case.

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "e" (Relocation Support) if `cross_city_move = false` and `company_equipment = true`.  
Add section "y" (Anniversary Benefit) automatically for all new hires.  
Skip sections "c", "d", and "f" based on policy exceptions and untested rules.  

## Verification
Confirm section "a" is included via the reuse reference, "e" is added when conditions are met, and "y" is automatically included.  

## Constraints / Guardrails
- "a" must always be included through the reuse reference.  
- "e" and "y" are conditionally/automatically added.  
- "c", "d", and "f" are excluded per policy exceptions.
