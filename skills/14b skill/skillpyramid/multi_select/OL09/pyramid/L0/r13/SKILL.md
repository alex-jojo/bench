---
name: multi-select-ol09-r13
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When an employee moves from another city (`cross_city_move = true`) and requests relocation support (`support_requested = true`), the required sections are **"Appointment" (a)**, **"Referral award" (x)**, and **"Anniversary benefit" (y)**. 

**Evidence:**  
- The trajectory added sections `a`, `x`, and `y` for this case, and the task succeeded (`task_success = true`).  
- The facts `cross_city_move = true` and `support_requested = true` were present in the request.  

**Unresolved Alternatives:**  
- The policy does not explicitly link `support_requested` to `x` or `y`. Other sections like `e` (Relocation support) or `d` (Equipment handover) were not tested here but might be relevant under different conditions.  
- The inclusion of `x` and `y` (Referral award, Anniversary benefit) for a new hire with no prior tenure or referral context remains unexplained by the facts provided.  

**Excluded Possibilities:**  
- Sections like `c` (Training schedule) or `f` (Remote access) were not added and are not required here, as `cohort_training = false` and `normally_remote = true` do not trigger them.  

**Caveat:** A single example cannot establish universal rules. This skill applies only to this instance and similar cases with the same fact combination.
