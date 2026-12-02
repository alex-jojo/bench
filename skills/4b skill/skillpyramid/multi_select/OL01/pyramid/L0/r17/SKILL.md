---
name: multi-select-ol01-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
The observations establish that the following sections are required based on the work order flags:  
- **Section a** (position, start date) is always required.  
- **Section b** (contact name, email) is always required.  
- **Section d** (handover method, date) is required when `cross_city_move` is true.  

**Rules Supported by Evidence:**  
1. **`cross_city_move` = true → Section d is required** (observed in this case).  
2. **`support_requested` = false → Relocation section (e) is not required** (evidence rules out its inclusion).  
3. **`cohort_training` = false → Training section (c) is not required** (evidence rules out its inclusion).  

**Unresolved Alternatives:**  
- **Training section (c)**: The reference includes `training_session` and `training_date`, but the draft omits it. The evidence does not confirm whether this field is required when `cohort_training` is false.  
- **Relocation section (e)**: The reference includes `relocation_contact` and `relocation_deadline`, but the draft omits it. The evidence does not confirm whether this section is required when `support_requested` is false.  

**Key Applicability:**  
- **Section d** is required for `cross_city_move = true` (observed in this case).  
- **Sections c and e** are not required in this instance due to `support_requested = false`, but this remains an untested possibility for other cases.  

**Trajectory ID:** R17  
**Observations:**  
- `cross_city_move = true` → Section d included.  
- `support_requested = false` → Sections c and e excluded.  
- `cohort_training = false` → Section c excluded.
