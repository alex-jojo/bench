---
name: multi-select-ol06-r18
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Equipment Handover (d)** is required when `company_equipment` is true.  
   - *Evidence:* The employee is issued company equipment (`company_equipment = true`), and the draft in the trajectory excluded `d`, contributing to task failure.  

2. **Relocation Support (e)** is required when `support_requested` is true.  
   - *Evidence:* The employee requested relocation support (`support_requested = true`), but `e` was omitted in the draft, leading to incomplete selection.  

3. **Onboarding Contact (b)** is likely required for all new hires, as its inclusion in the draft was rewarded.  
   - *Note:* The universal requirement for **Appointment (a)** is now delegated to the `universal-appointment-requirement` skill.  

**Untested Possibilities:**  
- **Training Schedule (c)** and **Remote Access (f)** may depend on other unobserved factors (e.g., non-cohort training requirements or hybrid work arrangements). Their inclusion in the draft was rewarded, but their necessity is not definitively tied to the given facts.  

**Excluded Alternatives:**  
- **Anniversary Benefit (y)** and **Referral Award (x)** are not triggered by the provided facts (e.g., no mention of tenure or referrals).  

**Unresolved Cases:**  
- The policy does not explicitly link `normally_remote = false` to **Remote Access (f)**, so its inclusion remains ambiguous.  

**Trajectory Citations:**  
- Task failure in the example (`task_success = false`) was due to missing `d` and `e`, despite including `a`, `b`, and `c` (which may not be strictly required).  

**Actionable Insight:**  
Always include `d` (equipment handover) and `e` (relocation support) when their respective facts are true. Avoid assuming sections like `c`, `f`, or `y` unless explicitly tied to the policy.

[reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: ensures Appointment (a) is included]

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: ensures Appointment (a) is included]
2. Include section "b" (Onboarding Contact) in the draft as a default requirement
3. If `company_equipment = true`, include section "d" (Equipment Handover)
4. If `support_requested = true`, include section "e" (Relocation Support)
5. Verify that all required sections are included and rewarded in the task outcome

## Verification
Confirm that section "a" is present in the onboarding draft via the `universal-appointment-requirement` reuse and that sections "d" and "e" are included when their respective facts are true.
