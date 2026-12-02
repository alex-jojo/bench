---
name: dependency-w05-r19
description: |
  Provisional Skill: **Core and Joint Preparation with Calibration and Tuning**
---

### Provisional Skill: **Core and Joint Preparation with Calibration and Tuning**

**Supported Rules:**  
1. **Core Treatment and Formation**: `treat_core` and `form_core` are prerequisites for assembling the unit.  
2. **Joint Shaping**: `shape_joint` must be completed before `assemble_unit` to ensure compatibility.  
3. **Calibration and Tuning**: `calibrate_bench` and `tune_unit` are required for product-vela acceptance, as their outputs are implicit in the acceptance rule.  
4. **Submission Condition**: All outputs in the product-vela acceptance rule (including calibration and tuning) must be completed before `finish_work_order`.  

**Applicability:**  
- The observed trajectory failed due to missing `calibrate_bench` and `tune_unit` steps, which are likely required by the product-vela acceptance rule.  
- The sequence `treat_core → form_core → shape_joint → assemble_unit` is valid but incomplete without calibration and tuning.  

**Unresolved Cases:**  
- The evidence does not confirm whether `calibrate_bench` and `tune_unit` are always required or if their omission was a unique failure in this instance.  
- Alternative explanations for rejection include insufficient process scores or unobserved dependencies (e.g., packaging via `package_unit`).  

**Cited Observations:**  
- The terminal rejection (`publication_rejected`) occurred despite completing 2/3 required outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`).  
- The `finish_work_order` step failed without `calibrate_bench` or `tune_unit` outputs, which were not executed.  

**Untested Possibility:**  
- The product-vela acceptance rule may require `calibrate_bench` and `tune_unit` in all cases, but this instance’s failure could also stem from unobserved constraints (e.g., process score thresholds).
