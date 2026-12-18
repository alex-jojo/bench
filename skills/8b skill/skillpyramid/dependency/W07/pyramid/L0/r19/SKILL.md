---
name: dependency-w07-r19
description: |
  Provisional Skill: **Product-Nova Acceptance Requires Core Treatment, Assembly, and Calibration**
---

### Provisional Skill: **Product-Nova Acceptance Requires Core Treatment, Assembly, and Calibration**  
**Supported Rules:**  
- **Core Preparation:** `treat_core` → `form_core` must be completed sequentially to produce a valid core (observed in steps 1–2).  
- **Joint Activation and Shaping:** `activate_joint` and `shape_joint` are prerequisites for `assemble_unit` (steps 3–5).  
- **Calibration as Final Step:** `calibrate_bench` is required before submission (step 6).  
- **Submission Tool:** `finish_work_order` must be used after all core and assembly steps but **does not require packaging or tuning** (untested).  

**Observations Establish:**  
- The trajectory completed `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and `calibrate_bench` (steps 1–6).  
- The submission via `finish_work_order` was rejected, indicating **missing or misordered outputs** in the acceptance rule for `product-nova`.  

**Unresolved Cases:**  
- **Untested Possibility:** `package_unit` or `tune_unit` might be required (e.g., if `product-nova` demands packaging).  
- **Ruled Out:** The submission was invalid due to incomplete steps (e.g., missing `package_unit` or incorrect order).  

**Alternative Explanations:**  
- The rejection could stem from unobserved dependencies (e.g., `tune_unit` after assembly).  
- The `calibrate_bench` might not be sufficient; additional calibration or validation steps could be required.  

**Key Constraint:** No single step guarantees success; the sequence and completeness of outputs determine validity.
