---
name: dependency-w02-r19
description: |
  Provisional Skill: **Product-nova Assembly Workflow**
---

### Provisional Skill: **Product-nova Assembly Workflow**

**Supported Rules & Observations:**  
- The trajectory shows that completing `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and `assemble_unit` generates intermediate outputs but fails submission via `finish_work_order`.  
- The `product-nova` target likely requires **all** outputs from `form_core`, `treat_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, and **`package_unit`** (untested in this case). The absence of `package_unit` in available outputs at submission suggests it is a required acceptance rule component.  
- `finish_work_order` was incorrectly used; the correct submission tool may be `deliver` (as `finish_work_order` rejected the publication).  

**Applicability:**  
- Always perform `package_unit` after `assemble_unit` to satisfy product-nova acceptance rules.  
- Inspect available outputs before submission to confirm all required components are present.  

**Unresolved Cases:**  
- Whether `tune_unit` is also required (not tested here).  
- Whether `deliver` vs. `finish_work_order` depends on the target type (product vs. local order).  

**Evidence Rules Out:**  
- Submitting without `package_unit` (observed failure).  

**Untested Possibility:**  
- Whether `tune_unit` is part of the acceptance rule for `product-nova`.
