---
name: multi-select-ol07-r20
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true.  
- **Equipment handover (d)** is required when `company_equipment` is true.  
- **Training schedule (c)** is excluded when `cohort_training` is false.  

**Observations:**  
- The trajectory added `e` (Relocation support) because `support_requested` was true.  
- `d` (Equipment handover) was added because `company_equipment` was true.  
- `c` (Training schedule) was not added, consistent with `cohort_training` being false.  

**Unresolved Alternatives:**  
- **Remote access (f)** was added despite `normally_remote` being false. The evidence does not rule out its inclusion, but it may depend on untested conditions (e.g., hybrid work policies).  
- **Referral award (x)** and **Anniversary benefit (y)** were added but are not directly tied to the provided facts. Their inclusion may depend on unstated criteria (e.g., tenure, referral status).  

**Excluded Possibilities:**  
- **Training schedule (c)** is not required when `cohort_training` is false, as confirmed by the absence of `c` in the draft.  

**Trajectory IDs:**  
- Steps 1 (add `a`), 2 (add `b`), 3 (add `d`), 4 (add `e`), 5 (add `f`), 6 (add `x`), 7 (add `y`).  
- Final submission failed due to incorrect or redundant sections (e.g., `x`, `y`, `f`).  

**Conclusion:**  
The skill prioritizes sections tied to explicit facts (`e`, `d`) and avoids those contradicted by the policy (`c`). Unresolved cases (e.g., `f`, `x`, `y`) require further testing.
