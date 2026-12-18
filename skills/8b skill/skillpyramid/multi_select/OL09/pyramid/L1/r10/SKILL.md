---
name: multi-select-ol09-r10
description: |
  **Skill:**
---

**Skill:**  
When an employee is moving from another city (`cross_city_move = true`), the sections **Appointment (a)** and **Training schedule (c)** are required. **Referral award (x)** and **Anniversary benefit (y)** may be included based on untested policies, as their applicability is not directly tied to the observed facts. **Relocation support (e)** is excluded because the employee did not request support (`support_requested = false`).  

**Evidence:**  
- `cross_city_move = true` and `cohort_training = false` necessitated **a** and **c** (rewarded in steps 1, 2).  
- **x** and **y** were added despite no direct linkage to the facts, indicating potential untested policies (unresolved alternative).  
- **e** was omitted, consistent with `support_requested = false`.  

**Unresolved:**  
The inclusion of **x** and **y** lacks explicit policy ties to the given facts, leaving their applicability as an untested possibility.

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "c" (Training schedule) as the second required step in every onboarding workflow for cross-city moves.

## Verification
Confirm section "a" (Appointment) is included via reuse and section "c" (Training schedule) is added to the draft before proceeding.

## Constraints / Guardrails
Must always include "a" through reuse when onboarding is initiated. "c" is required specifically for cross-city moves.

## Output
Sections "a" (Appointment) via reuse and "c" (Training schedule) added to the onboarding work order for cross-city moves.
