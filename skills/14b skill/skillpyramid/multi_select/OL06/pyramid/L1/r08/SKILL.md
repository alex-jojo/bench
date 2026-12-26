---
name: multi-select-ol06-r08
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Rule
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Relocation Support (Section `e`)** is required when `support_requested` is true. The trajectory excluded `e` despite the employee requesting relocation support, which likely caused the task failure. This establishes that `e` must be included when `support_requested = true`.  
- **Equipment Handover (Section `d`)** is not required when `company_equipment = false` (no equipment issued). The trajectory included `d` but earned 0 reward, ruling out its necessity in this case.  
- **Remote Access (Section `f`)** is not required when `normally_remote = true`. The trajectory included `f` but earned 0 reward, suggesting it is not mandated by the policy.  

**Unresolved Alternatives:**  
- **Onboarding Contact (Section `b`)** was included and rewarded, but its necessity is unclear. The policy does not explicitly link it to the given facts, so its inclusion may depend on unstated rules or contextual factors.  
- **Referral Award (Section `x`)** and **Anniversary Benefit (Section `y`)** were added but not rewarded, indicating they are not triggered by the current facts. However, their exclusion cannot be definitively ruled out without further evidence.  

**Evidence-Driven Exclusions:**  
- **Training Schedule (Section `c`)** was included but not rewarded. Since `cohort_training = false`, this section is likely irrelevant here.  
- **Remote Access (Section `f`)** and **Referral Award (Section `x`)** were added but not rewarded, aligning with their lack of factual triggers.  

**Trajectory Citations:**  
- Excluded `e` (relocation support) despite `support_requested = true` (ID: R08, steps 1–7).  
- Included `d` (equipment handover) when `company_equipment = false` (ID: R08, step 4).  
- Included `f` (remote access) when `normally_remote = true` (ID: R08, step 5).  

**Conclusion:**  
Include `e` when `support_requested = true`. Avoid `d` and `f` when their respective facts are false. Treat `b`, `x`, and `y` as context-dependent unless explicitly mandated by policy. Section `a` (Appointment) is universally required and must be included via [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion].

## Reuse Reference
[reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]

## Workflow
1. Include section "a" (Appointment) in the onboarding draft via [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Include section "e" (Relocation Support) if `support_requested = true`
3. Exclude sections "d" (Equipment Handover) and "f" (Remote Access) when `company_equipment = false` and `normally_remote = true`, respectively
4. Treat sections "b" (Onboarding Contact), "x" (Referral Award), and "y" (Anniversary Benefit) as context-dependent unless explicitly mandated by policy
