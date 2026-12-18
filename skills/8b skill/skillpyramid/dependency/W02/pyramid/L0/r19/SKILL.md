---
name: dependency-w02-r19
description: |
  Provisional Skill: **Product-Nova Acceptance Requires All Core Processing Outputs**
---

### Provisional Skill: **Product-Nova Acceptance Requires All Core Processing Outputs**  
**Supported Rules:**  
- **Dependency Chain:** `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` must be completed sequentially.  
- **Acceptance Rule:** A product-nova requires **all outputs** from the listed processing steps (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`), but **not** `package_unit` or `tune_unit` (as they were omitted in the trajectory).  
- **Submission Tool:** `finish_work_order` is valid for product targets, but **only if all required outputs are present**.  

**Observations Establish:**  
- The trajectory completed 5/6 required outputs (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`) but omitted `package_unit` (which is not explicitly required by the target).  
- The rejection (`publication_rejected`) confirms that **missing outputs** (or untested dependencies like `package_unit`) invalidate the product-nova acceptance rule.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `package_unit` or `tune_unit` be implicitly required for product-nova? The evidence does not confirm or deny this.  
- **Alternative Explanation:** The rejection might stem from an unobserved rule (e.g., sequence constraints or resource limits) rather than missing outputs.  

**Applicability:**  
This skill applies to work orders targeting product-nova, emphasizing the need to complete **all listed processing steps** before submission. However, untested dependencies (e.g., packaging or tuning) may still be required, necessitating further validation.
