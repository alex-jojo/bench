---
name: multi-select-ol09-r12
description: |
  Skill: Section Selection Based on Onboarding Facts
---

### Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
- **Equipment handover (d)** is required when `company_equipment` is true (observed in this case).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  
- **Relocation support (e)** is **not required** if `support_requested` is false (as in this case). The inclusion of `e` in the trajectory was incorrect, as it violates the policy.  
- **Referral award (x)** and **Anniversary benefit (y)** are unrelated to the given facts and should never be added unless explicitly triggered by other conditions (not present here).  

**Unresolved Alternatives:**  
- The policy does not clarify whether **Appointment (a)** or **Onboarding contact (b)** is universally required, but their inclusion in the trajectory did not lead to task success, suggesting they may not be mandatory here.  

**Excluded Possibilities:**  
- The trajectory’s addition of `e`, `x`, and `y` is invalid under the observed conditions.  

**Citations:**  
- Trajectory `R12` shows failure after adding `e`, `x`, and `y`, confirming their exclusion.  
- `d` and `f` are supported by the facts (`company_equipment` and `normally_remote`).
