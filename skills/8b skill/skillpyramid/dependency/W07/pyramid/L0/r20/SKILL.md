---
name: dependency-w07-r20
description: |
  Provisional Skill: Product Delivery Requires Packaging and Calibration
---

### Provisional Skill: Product Delivery Requires Packaging and Calibration

**Supported Rules:**  
- **Delivery Acceptance Rule:** A product delivery order requires all outputs in its acceptance rule, which includes `package_unit` (packaging-station output) and `calibrate_bench` (calibrated fixture output).  
- **Processing Dependencies:** Independent operations like `assemble_unit`, `tune_unit`, and `calibrate_bench` must be completed before packaging.  

**Observations:**  
- The trajectory failed at the `deliver` step due to `publication_rejected`, indicating missing required outputs.  
- The `package_unit` output was not produced, despite `calibrate_bench` being completed.  
- The initial stock included `form_core`, `shape_joint`, `treat_core`, and `activate_joint`, but these were not used in the steps.  

**Unresolved Cases:**  
- **Alternative Explanation:** The acceptance rule might not explicitly require `package_unit`, but the observed failure suggests it was necessary.  
- **Untested Possibility:** If the delivery rule required `package_unit`, then omitting it invalidates the product. However, the absence of `package_unit` in the steps is the only observed discrepancy.  

**Applicability:**  
This skill applies to product delivery orders where the acceptance rule includes packaging. It rules out the possibility that `calibrate_bench` alone suffices for delivery.  

**Citation:**  
The trajectory’s failure after `deliver` (step 4) confirms that `package_unit` was unexecuted, aligning with the observed rejection.
