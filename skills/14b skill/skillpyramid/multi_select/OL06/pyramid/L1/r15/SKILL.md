---
name: multi-select-ol06-r15
description: |
  Provisional Skill with universal appointment requirement
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is **true** and `support_requested` is **true**, section **e (Relocation support)** is required.  

**Observations:**  
- In trajectory **R15**, the employee moved from another city (`cross_city_move = true`) and requested relocation support (`support_requested = true`).  
- The draft included **x (Referral award)** and **y (Anniversary benefit)**, which are unrelated to the facts and were not rewarded. This rules out their inclusion in this context.  
- Section **e** was **not** added in the draft, contributing to the task failure (`task_success = false`).  

**Unresolved Alternatives:**  
- The inclusion of **c (Training schedule)** despite `cohort_training = false` remains untested. The policy does not explicitly link training schedules to cohort attendance.  
- **f (Remote access)** was added correctly due to `normally_remote = true`, but its necessity was not challenged in this case.  

**Exclusions:**  
- **x** and **y** are excluded here because no facts support their relevance (e.g., no mention of referrals or anniversaries).  

**Applicability:**  
This rule applies to any case where relocation support is requested and the employee is moving from another city. Alternative explanations (e.g., training schedules for non-cohort training) require further testing.  

**Cited Trajectory:**  
- **R15** (steps 1–8, outcome: `task_success = false`).

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding initiation | provides: mandatory appointment inclusion]
2. If `cross_city_move = true` and `support_requested = true`, add section **e (Relocation support)**
3. Exclude sections **x (Referral award)** and **y (Anniversary benefit)** as they are unrelated to the current facts
4. Verify that section **e** is added and rewarded in the task outcome

## Verification
Confirm that section **a (Appointment)** is present (via reuse reference) and section **e (Relocation support)** is added and rewarded in the task outcome.

## Constraints / Guardrails
- Section **a (Appointment)** is required unconditionally by policy
- Sections **x** and **y** are excluded unless explicitly triggered by relevant facts
- Section **e** is only added when both `cross_city_move` and `support_requested` are true
