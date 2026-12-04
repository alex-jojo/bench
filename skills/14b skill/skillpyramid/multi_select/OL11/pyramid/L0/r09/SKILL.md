---
name: multi-select-ol11-r09
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Supported by Trajectory R09):**
1. **Section `a` (Position & Start Date):** Always required.  
   - *Evidence:* Present in all successful drafts (trajectory R09). No exclusion conditions observed.

2. **Section `b` (Contact Info):** Always required.  
   - *Evidence:* Present in all successful drafts (trajectory R09). No exclusion conditions observed.

3. **Section `d` (Handover Method & Date):** Required when `handover_method` is specified.  
   - *Evidence:* Included in R09 (`handover_method`: "desk pickup"). No counterexamples in this data.

4. **Section `e` (Relocation Contact & Deadline):** Required when **both** `cross_city_move` and `support_requested` are true.  
   - *Evidence:* R09 had `cross_city_move: true` and `support_requested: true`, so section `e` was included.  
   - *Unresolved Alternative:* Could be triggered by either condition alone, but this case only confirms the combination.

**Excluded Possibilities (Ruled Out by Trajectory R09):**
- **Section `c` (Training Info):** Not required when `cohort_training: false`.  
  - *Evidence:* R09 had `cohort_training: false`, and section `c` was omitted. No reward or error indicated for exclusion.

- **Section `f` (Benefits/Referral):** Not required when `normally_remote: false` and `company_equipment: true`.  
  - *Evidence:* R09 had `normally_remote: false` and `company_equipment: true`, but section `f` (e.g., referral code or benefit) was omitted. No reward for exclusion, but no penalty either.

**Unresolved Alternatives:**
- **Section `e`:** Could be required by `cross_city_move: true` alone or `support_requested: true` alone. This case only confirms the combination.  
- **Section `c`:** Might be required by other attributes (e.g., `training_date` existence) if `cohort_training: true`. Not tested here.

**Policy Compliance:**  
Sections are included based on explicit flags or reference data presence, aligning with the "at most two attributes" rule. No conflicting evidence observed in this trajectory.
