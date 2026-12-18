---
name: dependency-w01-r09
description: |
  Provisional Skill: Sequential Processing for Product-Nova Acceptance
---

### Provisional Skill: Sequential Processing for Product-Nova Acceptance  
**Supported Rules:**  
1. **Core Formation First:** `form_core` must be executed first to produce the formed core, as it is a prerequisite for subsequent steps (e.g., `treat_core` is already in starting_stock, but `form_core` generates the required input for `assemble_unit`).  
2. **Joint Activation and Shaping:** `activate_joint` and `shape_joint` must follow `form_core` to create the shaped joint, which is required for `assemble_unit`.  
3. **Assembly and Calibration:** `assemble_unit` requires the shaped joint and formed core, while `calibrate_bench` must precede `tune_unit` to ensure proper tuning.  
4. **Final Submission:** `finish_work_order` is triggered only after all six outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`) are available, as these constitute the full acceptance rule for `product-nova`.  

**Observations:**  
- The trajectory confirms that executing these steps in this order completes the required outputs without conflicts.  
- `treat_core` was already in starting_stock, so it does not need to be explicitly called.  
- The sequence avoids redundant operations (e.g., no repeated tool use) and adheres to resource constraints (6 work units spent).  

**Unresolved Cases:**  
- Alternative sequences might exist if dependencies are looser (e.g., `calibrate_bench` could precede `assemble_unit` in some configurations).  
- The role of `package_unit` is untested here; it may or may not be required for other product variants.  

**Evidence Rules Out:**  
- Skipping `form_core` would fail, as the formed core is explicitly needed for `assemble_unit`.  
- Executing `tune_unit` before `calibrate_bench` would likely fail due to missing prerequisites.  

This skill applies to work orders requiring `product-nova` with the same toolset and starting_stock conditions.
