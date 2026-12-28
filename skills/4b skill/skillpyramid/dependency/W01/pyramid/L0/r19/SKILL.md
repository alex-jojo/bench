---
name: dependency-w01-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The work order requires completing all outputs in the product-nova acceptance rule before submission. The trajectory demonstrates that partial completion (e.g., `treat_core`, `form_core`, `assemble_unit`) fails to meet acceptance criteria, as the final `finish_work_order` was rejected.  

**Observed Conditions:**  
- Starting stock includes `output:activate_joint`.  
- Required outputs for product-nova include `output:assemble_unit` (completed) and likely additional steps like `package_unit` or `tune_unit` (uncompleted).  
- The `finish_work_order` tool was called but rejected, indicating missing acceptance criteria.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could the product-nova acceptance rule exclude `package_unit` or `tune_unit`?  
- **Evidence Rules Out:** The rejection of `finish_work_order` confirms that all outputs in the acceptance rule must be present. Partial steps (e.g., `assemble_unit` alone) are insufficient.  

**Alternative Explanations:**  
- The rejection may stem from unobserved resource constraints (e.g., work units) or untracked dependencies.  
- The acceptance rule might require outputs beyond the explicitly listed ones (e.g., `calibrate_bench` or `shape_joint`).  

**Actionable Rule:**  
Submit only when all outputs in the product-nova acceptance rule are completed, including any implicit dependencies inferred from the acceptance criteria.
