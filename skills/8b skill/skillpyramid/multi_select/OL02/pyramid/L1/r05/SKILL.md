---
name: multi-select-ol02-r05
description: |
  Skill to select onboarding sections based on employee attributes with delegated appointment and remote access rules
---

**Skill:**  
When an employee requests relocation support (`support_requested = true`), the "Relocation support" section (e) must be included. Company-issued equipment (`company_equipment = true`) requires the "Equipment handover" section (d). The "Training schedule" (c) is unnecessary if cohort training is explicitly waived (`cohort_training = false`).  

[reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory a/f sections]  

**Evidence:**  
- `support_requested = true` → e is required  
- `company_equipment = true` → d is required  
- `cohort_training = false` → c is excluded  

**Workflow:**  
1. If `support_requested = true`, add "e" (Relocation support)  
2. If `company_equipment = true`, add "d" (Equipment handover)  
3. If `cohort_training = false`, exclude "c" (Training schedule)  
4. If `cross_city_move = true` or `normally_remote = true`, invoke [reuse skill: appointment-remote-access] to determine "a" (Appointment) and/or "f" (Remote access)  
5. Ensure no other sections are included  

**Verification:**  
- Confirm "e" is present when `support_requested = true`  
- Confirm "d" is present when `company_equipment = true`  
- Confirm "c" is excluded when `cohort_training = false`  
- Confirm "a" and/or "f" are present based on `cross_city_move` and `normally_remote`  

**Constraints:**  
- Only applies to sections e, d, a, and f  
- "c" is excluded under specific conditions  
- Must be used with [reuse skill: appointment-remote-access] for a/f logic
