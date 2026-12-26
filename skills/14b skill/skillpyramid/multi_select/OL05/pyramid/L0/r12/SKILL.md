---
name: multi-select-ol05-r12
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**  
- **Appointment (a)** is required when the employee is moving from another city (`cross_city_move = true`).  
- **Training schedule (c)** is required when company equipment is issued (`company_equipment = true`) and cohort training is not attended (`cohort_training = false`).  
- **Remote access (f)** is required when the employee usually works on-site (`normally_remote = false`) but company equipment is issued (`company_equipment = true`).  
- **Referral award (x)** is required when the employee is moving from another city (`cross_city_move = true`), though this may depend on unstated policy details.  

**Evidence:**  
- `cross_city_move = true` and `company_equipment = true` triggered the inclusion of **a**, **c**, and **x**.  
- `normally_remote = false` and `company_equipment = true` justified **f**.  
- **d** (Equipment handover) and **e** (Relocation support) were excluded due to `support_requested = false`.  

**Unresolved Alternatives:**  
- **x** (Referral award) may not directly correlate with `cross_city_move = true` alone, as the policy does not explicitly link these.  
- **b** (Onboarding contact) and **y** (Anniversary benefit) were untested and not required in this case.  

**Trajectory IDs & Observations:**  
- Steps 1–4 (add_section calls) and the final submit confirmed the inclusion of **a**, **c**, **x**, and **f**.  
- Task success confirms this set as correct for the given facts.  

**Note:** This skill applies only to this instance. A single example cannot generalize rules (e.g., **x** may not always apply to `cross_city_move`). Alternative explanations for **x** and **f** remain possible.
