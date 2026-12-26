---
name: dependency-w01-r19
description: |
  Provisional Skill: **Product-Nova Assembly Sequence**
---

### Provisional Skill: **Product-Nova Assembly Sequence**

**Observed Rules:**  
- To produce `product-nova`, the following outputs must be completed in sequence:  
  1. `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `package_unit`  
  2. `activate_joint` is pre-supplied in starting_stock and not required for submission.  
  3. `finish_work_order` must be called **only after** all required outputs are available (including `package_unit`).  

**Applicability:**  
- The trajectory confirms that completing `assemble_unit` alone (without `package_unit`) fails submission.  
- The acceptance rule for `product-nova` requires **all outputs** from `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, and `package_unit`.  

**Unresolved Cases:**  
- The exact acceptance rule for `product-nova` is not explicitly defined in the provided context.  
- Alternative explanations:  
  - Could `tune_unit` replace `package_unit` in the sequence? (Unlikely, as `package_unit` was not attempted in the failed trajectory.)  
  - Could `deliver` be used instead of `finish_work_order`? (Unconfirmed; `deliver` is reserved for delivery acceptance, not product-nova.)  

**Evidence-Ruled-Out Possibilities:**  
- Repeating steps (e.g., re-running `treat_core`) is invalid and scraps the workpiece.  
- Skipping `package_unit` definitively fails submission, as shown in the rejected `finish_work_order` attempt.  

**Actionable Insight:**  
Always verify that `package_unit` is completed before final submission for `product-nova`.
