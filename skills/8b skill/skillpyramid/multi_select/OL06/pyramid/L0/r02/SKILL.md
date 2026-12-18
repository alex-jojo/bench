---
name: multi-select-ol06-r02
description: |
  **Skill:**
---

**Skill:**  
Based on the trajectory, the following rules are supported:  
1. **Training schedule (c)** is required when `cohort_training` is true.  
2. **Relocation support (e)** is required when `cross_city_move` is true, regardless of `support_requested`.  
3. **Appointment (a)** is likely always required for onboarding.  

**Unresolved Cases:**  
- **Equipment handover (d)** was added despite `company_equipment` being false. This could indicate a policy requiring it for cross-city moves, but this is untested.  
- **Remote access (f)** and **Referral award (x)** were included without clear evidence from the facts, suggesting alternative policies not addressed in this instance.  

**Evidence:**  
- `cohort_training` = true → `c` added.  
- `cross_city_move` = true → `e` added (despite `support_requested` = false).  
- `a` added as a default for onboarding.  
- `d`, `f`, and `x` added without explicit policy alignment, leaving their applicability unresolved.  

**Trajectory IDs:**  
- `R02` confirms `c`, `e`, and `a` are required under the given conditions.  
- `d`, `f`, and `x` remain untested possibilities.
