---
name: multi-select-ol09-r06
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When an employee is moving from another city (`cross_city_move: true`) but has not requested relocation support (`support_requested: false`), and works remotely (`normally_remote: true`) without company-issued equipment (`company_equipment: false`), the required sections are **Appointment (a)**, **Referral award (x)**, and **Anniversary benefit (y)**. 

**Evidence:**  
- The trajectory added sections `a`, `x`, and `y` and achieved `task_success: true`.  
- No reward was given for `c` (Training schedule) or `d` (Equipment handover), implying these were not required here despite `cohort_training: true` and `company_equipment: false`.  

**Unresolved Alternatives:**  
- **Untested:** Whether `c` (Training schedule) is required for `cohort_training: true` (policy may require it independently).  
- **Excluded:** `e` (Relocation support) is not needed here due to `support_requested: false`, even though `cross_city_move: true`.  

**Note:** This rule applies only to this specific combination of facts. A single example cannot establish universal rules.
