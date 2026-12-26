---
name: multi-select-ol09-r19
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
Include **c (Training schedule)** if `cohort_training` is true.  
Include **d (Equipment handover)** if `company_equipment` is true.  
Include **e (Relocation support)** if `support_requested` is true, regardless of `cross_city_move`.  

**Observations:**  
- Trajectory R19 added sections `a`, `b`, and `f` but failed. The reward was 3, but task success was false, indicating missing required sections.  
- The employee has `cohort_training=true` (requires **c**), `company_equipment=true` (requires **d**), and `support_requested=true` (requires **e**).  

**Unresolved Alternatives:**  
- `cross_city_move=false` might suggest **e** is unnecessary, but the policy explicitly requires **e** when `support_requested=true`.  
- `normally_remote=false` rules out **f (Remote access)**, but this was added in the failed attempt.  

**Excluded Possibilities:**  
- Sections **a**, **b**, and **f** are not required here. The evidence does not support their inclusion.  

**Next Steps:**  
Add **c**, **d**, and **e** to the draft and submit.
