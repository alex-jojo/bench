---
name: multi-select-ol12-r01
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When the initial request involves a new employee starting on a specific date (e.g., "starts on 2027-05-31") and mentions "relocation support" or "company equipment," **sections a (Appointment), x (Referral award), and y (Anniversary benefit)** are required. 

**Evidence:**  
- Trajectory `R01` successfully added sections `a`, `x`, and `y` and achieved `task_success: true`.  
- The initial request explicitly mentioned "relocation support" (support_requested = true) and "company equipment" (company_equipment = true), but sections `e` (Relocation support) and `d` (Equipment handover) were **not** added. This suggests the policy **does not** require these sections despite the facts.  

**Untested Possibilities:**  
- Whether sections `d` (Equipment handover) or `e` (Relocation support) are ever required for similar cases (e.g., if `support_requested` = true but `cross_city_move` = true).  
- Whether sections `x` and `y` are universally required for all new hires or only under specific conditions (e.g., tenure, referral status).  

**Excluded Alternatives:**  
- Sections `c` (Training schedule) and `f` (Remote access) were not added in this case, and the evidence does not rule out their use in other scenarios.  
- The absence of `section e` despite `support_requested = true` indicates that **relocation support** (section `e`) is **not** always required when requested, per the policy.  

**Note:** A single example cannot establish universal rules. The observed pattern may not generalize to cases where `cross_city_move` = true or `cohort_training` = true.
