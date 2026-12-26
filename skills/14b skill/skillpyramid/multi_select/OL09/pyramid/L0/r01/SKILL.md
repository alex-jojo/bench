---
name: multi-select-ol09-r01
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Onboarding contact (b)** is required for all onboarding tasks, as it provides contact information for the employee.  
- **Remote access (f)** is required when `normally_remote` is true, as the employee will work remotely.  
- **Equipment handover (d)** is excluded when `company_equipment` is false.  
- **Relocation support (e)** is excluded when `support_requested` is false.  
- **Training schedule (c)** is excluded when `cohort_training` is false.  

**Observations from Trajectory R01:**  
- The draft included `d` (Equipment handover) and `x`/`y` (Referral award, Anniversary benefit), which are unrelated to the facts (`company_equipment = false`, `support_requested = false`, `cohort_training = false`).  
- The correct sections should be `b` (Onboarding contact) and `f` (Remote access), as these align with `normally_remote = true` and standard onboarding requirements.  

**Unresolved Alternatives:**  
- `Appointment (a)` was added but not required, as the task focused on the welcome letter, not scheduling.  
- `Referral award (x)` and `Anniversary benefit (y)` were added but have no factual basis in the request.  

**Evidence:**  
- `company_equipment = false` → `d` excluded.  
- `normally_remote = true` → `f` required.  
- `support_requested = false` → `e` excluded.  
- `cohort_training = false` → `c` excluded.  
- `b` is a standard onboarding requirement.  

**Provisional Rule:**  
Include `b` and `f` when `normally_remote = true`. Exclude `d`, `e`, and `c` based on their respective fact conditions. Avoid adding sections without factual alignment (e.g., `x`, `y`).
