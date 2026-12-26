---
name: multi-select-ol05-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1:**  
If `support_requested` is true, include **e (Relocation support)**.  
*Evidence:* Trajectory R11 included section e when the employee requested relocation support (`support_requested = true`).  

**Rule 2:**  
If `company_equipment` is true, include **d (Equipment handover)**.  
*Evidence:* Trajectory R11 included section d when the company issued equipment (`company_equipment = true`).  

**Rule 3:**  
Sections **a (Appointment)**, **b (Onboarding contact)**, and **c (Training schedule)** are likely required by default for all onboarding work orders, regardless of specific facts.  
*Evidence:* These sections were added in R11 and contributed to task success, even though `cohort_training = false` (which might suggest section c is unnecessary).  

**Unresolved Alternative:**  
Section **y (Anniversary benefit)** was included in R11, but no fact directly links it to the request (e.g., no mention of an anniversary). This may indicate a policy dependency on an unobserved condition or an error in the trajectory.  

**Excluded Possibility:**  
Section **f (Remote access)** was not added in R11, despite `normally_remote = true`. The evidence does not rule out its necessity, but the task succeeded without it, so its applicability remains unresolved.  

**Conclusion:**  
The trajectory confirms mandatory inclusion of e and d based on explicit facts. Sections a, b, and c are likely universal requirements. Section y’s inclusion lacks clear justification, and f’s exclusion does not violate the policy. Alternative explanations for y and f require further testing.
