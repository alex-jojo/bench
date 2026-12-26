---
name: multi-select-ol10-r12
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move = true`) and attending cohort training (`cohort_training = true`), the sections **"Appointment" (a)**, **"Referral award" (x)**, and **"Anniversary benefit" (y)** are required.  

**Evidence from Trajectory (R12):**  
- The employee's `cross_city_move` and `cohort_training` facts were both true.  
- The successful submission included sections **a**, **x**, and **y** (rewarded with 1 point each).  
- No other sections (e.g., `e` for relocation support or `c` for training schedule) were added, though these might be alternatives under different policies.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `e` (relocation support) is required despite `support_requested = false` or if `c` (training schedule) is mandatory for `cohort_training = true`.  
- **Ruled out:** The example explicitly excluded `d` (equipment handover) and `f` (remote access), but these may be irrelevant here due to `company_equipment = false` and `normally_remote = false`.  

**Limitation:** This rule applies only to this instance. A single example cannot confirm universal applicability. Other scenarios (e.g., `support_requested = true`) may require different sections.
