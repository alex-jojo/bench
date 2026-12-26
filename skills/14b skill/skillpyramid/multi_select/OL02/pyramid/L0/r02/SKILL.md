---
name: multi-select-ol02-r02
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Add "Appointment" (a)** when onboarding a new employee, as it is foundational for any welcome process.  
- **Add "Onboarding contact" (b)** to provide necessary contact details for the new hire.  
- **Add "Training schedule" (c)** if the employee will attend cohort training (`cohort_training = true`).  
- **Add "Equipment handover" (d)** when company equipment is issued (`company_equipment = true`).  

**Exclusions:**  
- **Do not add "Relocation support" (e)** if the employee has not requested it (`support_requested = false`), even if they are moving from another city (`cross_city_move = true`).  
- **Do not add "Remote access" (f)** if the employee usually works on-site (`normally_remote = false`).  
- **Do not add "Referral award" (x)** or **"Anniversary benefit" (y)** unless explicitly tied to the employee’s request or policy (not applicable here).  

**Unresolved Alternatives:**  
- The inclusion of "Remote access" (f) in the trajectory (rewarded) conflicts with `normally_remote = false`. This may indicate a policy edge case or misalignment between section names and factual triggers.  
- The trajectory added irrelevant sections (x, y), which were not required by the facts or policy.  

**Evidence:**  
- Trajectory IDs: `R02`  
- Observations: Rewards for `a`, `f`, `x`, `y` suggest partial alignment with policy, but the final `task_success = false` confirms over-inclusion.  
- Policy: Sections depend on factual triggers, not names (e.g., `e` is excluded despite `cross_city_move = true`).  

**Applicability:**  
This skill applies to onboarding workflows where factual triggers (e.g., `cohort_training`, `company_equipment`) directly map to required sections. Unrelated sections (e.g., `x`, `y`) should be excluded unless explicitly mandated.
