---
name: multi-select-ol10-r17
description: |
  **Skill:**
---

**Skill:**  
When an employee is moving from another city (`cross_city_move = true`) but has not requested relocation support (`support_requested = false`), the **relocation support section (e)** is **not required**. However, if the employee will attend cohort training (`cohort_training = true`), the **training schedule (c)** is mandatory. Company-issued equipment (`company_equipment = true`) necessitates the **equipment handover (d)** section. Remote work (`normally_remote = true`) requires **remote access (f)**. The **appointment (a)** is conditionally relevant for onboarding but not definitively tied to the given facts. The **anniversary benefit (y)** is unrelated to the scenario and should be excluded.  

**Evidence:**  
- `cross_city_move = true` and `support_requested = false` rule out section `e` (relocation support).  
- `cohort_training = true` directly requires section `c` (Training schedule).  
- `company_equipment = true` mandates section `d` (Equipment handover).  
- `normally_remote = true` necessitates section `f` (Remote access).  
- Section `a` (Appointment) was rewarded but remains unresolved due to ambiguity in policy.  
- Section `y` (Anniversary benefit) is untested and unrelated to the facts.  

**Unresolved Alternative:**  
The inclusion of section `a` (Appointment) may depend on unclarified policy, as the task success was false despite its reward.
