---
name: multi-select-ol06-r17
description: |
  Provisional Skill with Universal Appointment Reuse
---

### Provisional Skill

**Supported Rules:**  
- **Section `c` (Training schedule)** is required when `cohort_training` is true.  
- **Section `d` (Equipment handover)** is required when `company_equipment` is true.  
- [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of Appointment section (a)]  
- **Section `f` (Remote access)** is conditionally required regardless of `normally_remote` status.  

**Unresolved Cases:**  
- **Sections `x` (Referral award)** and **`y` (Anniversary benefit)** are excluded due to lack of explicit policy justification.  
- **Section `e` (Relocation support)** remains untested despite `support_requested` being true.  

**Evidence:**  
- Trajectory IDs: `R17` (task success with draft: `a, c, d, f`).  
- Observations: Rewards confirm inclusion of `a, c, d, f` based on verifiable conditions.  

**Conclusion:**  
Adhere strictly to sections explicitly tied to known facts (e.g., `c`, `d`, `f`) and exclude unverified sections (`x`, `y`) until policy justification is established.  

--- 

# Multi-Select Onboarding Logic (r17)

## Purpose
Determine required onboarding sections based on employee facts and universal policy rules.

## When to Use
During onboarding task initialization when employee-specific facts are available.

## Inputs / Expected Context
- Employee facts: `cohort_training`, `company_equipment`, `normally_remote`, `support_requested`
- Policy rules: Universal appointment requirement, conditional section rules

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. If `cohort_training` is true, add section `c` (Training schedule)
3. If `company_equipment` is true, add section `d` (Equipment handover)
4. If `normally_remote` is false, add section `f` (Remote access) despite policy ambiguity

## Verification
Confirm draft contains:
- Section `a` (Appointment) via reuse reference
- Sections `c`, `d`, or `f` based on verifiable facts
- No unverified sections (`x`, `y`) unless explicitly justified

## Constraints / Guardrails
- Exclude sections without explicit policy or fact justification
- Do not assume conditional logic for untested sections
- Maintain strict separation between universal rules and conditional logic

## Output
A validated onboarding draft containing only policy-compliant, fact-justified sections
