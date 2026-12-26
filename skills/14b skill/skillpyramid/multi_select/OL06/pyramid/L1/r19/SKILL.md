---
name: multi-select-ol06-r19
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Enforcement
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: ensures Appointment (a) is included]  
- **Onboarding contact (b)** is required for all new hires, regardless of other conditions.  
- **Training schedule (c)** is added even if the employee does not attend cohort training, suggesting it may be a general onboarding requirement.  
- **Equipment handover (d)** is required when `company_equipment` is true.  
- **Anniversary benefit (y)** is included here, though its direct linkage to the facts (e.g., `normally_remote` or `support_requested`) is unresolved.  

**Exclusions:**  
- **Relocation support (e)** is not required despite `support_requested` being true, possibly because `cross_city_move` is false.  
- **Remote access (f)** is not required, even though `normally_remote` is true, indicating it may not be universally mandatory.  

**Unresolved Alternatives:**  
- The inclusion of **Anniversary benefit (y)** lacks a clear factual basis in this case. It may depend on other unobserved conditions (e.g., tenure, role type).  
- The necessity of **Training schedule (c)** when `cohort_training` is false remains untested in this instance.  

**Evidence:**  
- Trajectory R19 shows successful submission with sections `a, b, c, d, y`.  
- `cross_city_move: false`, `support_requested: true`, `normally_remote: true`, `company_equipment: true`, `cohort_training: false`.  

**Note:** A single example cannot confirm universal rules. Further data is needed to validate dependencies for `y` and `c`.
```

```text
# Provisional Skill for Onboarding Section Selection

## Purpose
Select onboarding sections based on employee-specific facts while enforcing universal appointment requirement through reuse.

## When to Use
When processing onboarding work orders with conditional section requirements.

## Inputs / Expected Context
- Employee facts: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Catalog of available sections (a-y)

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Add section "b" (Onboarding contact) unconditionally
3. Add section "c" (Training schedule) regardless of `cohort_training` value
4. Add section "d" (Equipment handover) if `company_equipment` is true
5. Add section "y" (Anniversary benefit) based on unresolved conditions
6. Exclude section "e" (Relocation support) when `cross_city_move` is false
7. Exclude section "f" (Remote access) even when `normally_remote` is true

## Verification
Confirm that:
- Section "a" was included via reuse reference
- Section "b" is present in all submissions
- Section "c" appears even when `cohort_training` is false
- Section "d" only appears when `company_equipment` is true

## Constraints / Guardrails
- Must not override universal-appointment-requirement policy
- Cannot assume Anniversary benefit (y) is universally applicable
- Training schedule (c) inclusion when `cohort_training` is false requires further validation

## Output
A onboarding draft containing sections a, b, c, d, y with conditional logic applied
