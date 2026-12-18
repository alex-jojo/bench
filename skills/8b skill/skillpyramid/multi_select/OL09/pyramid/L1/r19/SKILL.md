---
name: multi-select-ol09-r19
description: |
  Provisional Skill: Onboarding Section Requirements Based on Facts
---

### Provisional Skill: Onboarding Section Requirements Based on Facts

**Supported Rules:**  
- **Section "a" (Appointment)** is always required.  
- **Section "b" (Onboarding contact)** is always required.  
- **Section "c" (Training schedule)** is required if `cohort_training` is true.  
- **Section "d" (Equipment handover)** is required if `company_equipment` is true.  
- **Section "e" (Relocation support)** is required if `support_requested` is true.  

**Observations from Trajectory (R19):**  
- Adding **"a"** and **"b"** was rewarded, confirming their mandatory inclusion.  
- Adding **"f" (Remote access)** was rewarded, but the evidence (`normally_remote` is false) does not support its necessity. This is an **untested possibility**.  
- Sections **"c"**, **"d"**, and **"e"** were omitted, leading to task failure. Their absence contradicts the policy rules derived from the facts.  

**Unresolved Alternatives:**  
- The inclusion of **"f"** may be an error or a policy exception not covered by the given rules.  
- The task failure highlights that **"c"**, **"d"**, and **"e"** are required but were not added, indicating a gap in the initial selection.  

**Citation:**  
- Trajectory R19's steps (adding "a", "b", "f") and outcome (task_success: false) validate the necessity of "c", "d", and "e" under the given facts. The reward for "f" suggests it may be an untested policy edge case.

# Onboarding Section Requirements Based on Facts

## Purpose
Determines required onboarding sections based on employee attributes and policy rules.

## When to Use
When selecting sections for a new employee's onboarding work order.

## Inputs / Expected Context
- `cohort_training` (boolean)
- `company_equipment` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the first required step in every onboarding workflow.

Add section "b" (Onboarding contact) as a mandatory requirement.

If `cohort_training` is true, add section "c" (Training schedule).

If `company_equipment` is true, add section "d" (Equipment handover).

If `support_requested` is true, add section "e" (Relocation support).

## Verification
Confirm sections "a" and "b" are included in the draft before proceeding with conditional sections.

## Constraints / Guardrails
- "a" and "b" are always required.
- Conditional sections depend on specific facts.
- "f" (Remote access) may be added but is not policy-mandated.

## Output
Sections "a", "b", and conditionally "c", "d", or "e" added to the onboarding work order.
