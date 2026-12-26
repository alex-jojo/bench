---
name: multi-select-ol04-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When an employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`), the required sections include **Appointment (a)**, **Remote access (f)**, **Anniversary benefit (y)**, and **Referral award (x)**.  

**Evidence:**  
- The trajectory includes adding `a`, `f`, `y`, and `x` (rewarded steps) and successfully submits them.  
- Despite `support_requested = true`, **Relocation support (e)** was not added, indicating it is **not required** under these conditions.  
- The policy does not require sections to align with intuitive expectations (e.g., `e` is not mandated here).  

**Unresolved Alternatives:**  
- The inclusion of `y` (Anniversary benefit) and `x` (Referral award) may depend on other unobserved facts or fixed policy rules unrelated to the provided conditions.  
- Whether `f` (Remote access) is required when `normally_remote = false` remains untested in this case.  

**Citations:**  
- Trajectory R16: Steps 1–4 (sections `a`, `f`, `y`, `x` rewarded).  
- Outcome: `task_success = true` with draft `["a", "f", "y", "x"]`.  

**Note:** This skill applies only to the observed conditions and does not generalize to other scenarios (e.g., `e` may be required in different contexts).
