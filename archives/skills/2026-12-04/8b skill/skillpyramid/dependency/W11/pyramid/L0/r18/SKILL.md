---
name: dependency-w11-r18
description: |
  Provisional Skill: **Complete All Required Outputs Before Submission**
---

### Provisional Skill: **Complete All Required Outputs Before Submission**

**Supported Rules:**  
- A product-orion order requires **all outputs in its acceptance rule** to be completed.  
- The **`finish_work_order`** tool must be used **only after all required outputs** (e.g., `form_core`, `shape_joint`, `assemble_unit`, `package_unit`) are available.  
- The **`deliver`** tool is explicitly reserved for delivery acceptance, not product-orion.  

**Observations:**  
1. The trajectory completed **5 outputs** (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`) but **missed `package_unit`**, which is likely a required output for `product-orion`.  
2. The submission via `finish_work_order` failed with `publication_rejected`, indicating **incomplete outputs** (e.g., missing `package_unit`) invalidated the product.  
3. The **process_score** (0.6) matched the `necessary_output_process_score`, but **missing outputs** (not captured by the score) caused rejection.  

**Untested Possibility:**  
- The `package_unit` step might be **optional** in some configurations, but the evidence here rules out this case.  
- The `tune_unit` step was not attempted, but it is **not required** for `product-orion` based on the observed failure.  

**Alternative Explanations:**  
- The `calibrate_bench` output might be **redundant** for `product-orion`, but the rejection suggests it is **required**.  
- The `finish_work_order` tool might require **additional prerequisites** (e.g., `tune_unit`) not observed in the trajectory.  

**Applicability:**  
This skill applies to **product-orion** orders where the acceptance rule includes outputs like `package_unit`. It does **not** apply to local orders or delivery acceptance.
