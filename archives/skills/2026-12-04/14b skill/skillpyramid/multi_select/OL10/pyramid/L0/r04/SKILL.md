---
name: multi-select-ol10-r04
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Inclusion Rules (Based on R04 Observations):**  
1. **Section `a` (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (R04).  
2. **Section `b` (Contact Info):** Always required.  
   - *Evidence:* Included in R04.  
3. **Section `c` (Training Details):** Required if `cohort_training` is **true**.  
   - *Evidence:* `cohort_training: true` in R04, and section `c` was included.  
4. **Section `e` (Relocation Contact/Deadline):** Required if `cross_city_move` is **true**.  
   - *Evidence:* `cross_city_move: true` in R04, and section `e` was included.  
5. **Section `f` (Access Slot):** Required if `normally_remote` is **true**.  
   - *Evidence:* `normally_remote: true` in R04, and section `f` was included.  

**Excluded Sections (Based on R04 Observations):**  
- **Company Equipment Sections:** Excluded if `company_equipment` is **false**.  
  - *Evidence:* `company_equipment: false` in R04, and no equipment-related sections were included.  
- **Relocation Support Sections:** Excluded if `support_requested` is **false**.  
  - *Evidence:* `support_requested: false` in R04, and no support-related sections were included.  

**Unresolved Alternatives:**  
- **Section `e` (Relocation):** Could depend on both `cross_city_move` and `support_requested` (e.g., only included if both are true). However, R04 shows it was included with `support_requested: false`, so this combination is **not ruled out**.  
- **Section `f` (Access Slot):** Might also depend on `handover_method` (e.g., only included for "desk pickup"). This remains **untested** in R04.  

**Limitations:**  
- A single episode cannot confirm "always" or "never" rules. For example, section `c` might also depend on `training_date` being present in the work order.  
- Alternative explanations (e.g., section `e` being required by default) are **not excluded** by this data.  

**Actionable Guidance:**  
Use the above rules as a starting point, but validate against additional episodes to confirm dependencies and resolve ambiguities.
