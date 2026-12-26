---
name: multi-select-ol02-r19
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e)** is required if `cross_city_move` is true **and** `support_requested` is true. Observed in trajectory R19 (cross_city_move=true, support_requested=true), but section **e** was not added.  
- **Training Schedule (c)** is required if `cohort_training` is true. Observed in R19 (cohort_training=true), but section **c** was not added.  
- **Equipment Handover (d)** is required if `company_equipment` is true. Observed in R19 (company_equipment=true), but section **d** was not added.  
- **Remote Access (f)** is **not required** if `normally_remote` is false (on-site work). Added in R19 (f) but this contradicts the fact `normally_remote=false`.  
- **Anniversary Benefit (y)** has no direct factual link to the request and was added in R19 but is unrelated to the observed conditions.  

**Unresolved Alternatives:**  
- The policy may require **Onboarding Contact (b)** or **Appointment (a)** in all cases, but these cannot be confirmed from the evidence. Trajectory R19 added **a** (Appointment) but task success was false, suggesting it may not be required.  

**Excluded Possibilities:**  
- Sections **x** (Referral award) and **y** (Anniversary benefit) are unrelated to the observed facts and were not required in R19.  

**Caveats:**  
- A single episode (R19) cannot establish universal rules. For example, `cohort_training=true` may sometimes require **c** (Training schedule) but not always.  
- Conflicts exist between added sections (e.g., **f** added despite `normally_remote=false`).  

**Trajectory Evidence:**  
- R19: `cross_city_move=true`, `support_requested=true` → **e** required (not added).  
- R19: `cohort_training=true` → **c** required (not added).  
- R19: `company_equipment=true` → **d** required (not added).  
- R19: `normally_remote=false` → **f** excluded (but added).
