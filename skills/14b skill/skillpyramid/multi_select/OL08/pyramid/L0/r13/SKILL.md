---
name: multi-select-ol08-r13
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
- **Include "e" (Relocation support)** when `cross_city_move` and `support_requested` are both true (observed in R13, excluded in steps but required per policy).
- **Include "c" (Training schedule)** when `cohort_training` is true (missing in R13 steps; reward 0 for adding irrelevant sections like "x" and "y").
- **Include "d" (Equipment handover)** when `company_equipment` is true (correctly added in R13).
- **Include "a" (Appointment)** and **"b" (Onboarding contact)** as standard mandatory sections (rewarded in R13 steps).

**Unresolved Alternatives:**
- **"f" (Remote access)** is untested here (employee works on-site, but policy does not explicitly rule it out).
- **"x" (Referral award)** and **"y" (Anniversary benefit)** are not tied to any facts in this case and were incorrectly added in R13.

**Excluded Possibilities:**
- Sections not tied to the five facts (e.g., "x," "y") are ruled out unless additional context applies.

**Trajectory Citations:**
- R13 steps added irrelevant sections ("x," "y") and omitted required ones ("c," "e"), leading to task failure.  
- Reward patterns confirm "a," "b," and "d" are valid but "c" and "e" were missing.
