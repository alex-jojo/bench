---
name: dependency-w10-r11
description: |
  Provisional Skill: `form_core_requires_calibration`
---

### Provisional Skill: `form_core_requires_calibration`  
**Supported Rules:**  
- **Rule 1:** `form_core` requires the output of `calibrate_bench` (calibrated fixture) as a prerequisite.  
- **Rule 2:** The `form_core` tool cannot be executed without completing `calibrate_bench` first.  

**Observations:**  
- In the trajectory, `form_core` failed with a `missing_processing_prerequisite` error after `shape_joint` was completed but `calibrate_bench` was not executed.  
- The starting stock included `output:activate_joint` but not `output:calibrate_bench`, and the trajectory did not attempt `calibrate_bench` before `form_core`.  
- The failure rules out the possibility of executing `form_core` without `calibrate_bench` in this context.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `form_core` require additional inputs beyond `calibrate_bench` (e.g., `shape_joint` or `activate_joint`)? The evidence does not confirm or refute this, as the trajectory only tested the absence of `calibrate_bench`.  
- **Untested Possibility:** If `calibrate_bench` is completed, would `form_core` succeed? This remains unverified in the provided data.  

**Applicability:**  
This skill applies to workflows where `form_core` is the target output and `calibrate_bench` is a prerequisite. It does not generalize to all instances (e.g., if `form_core` is part of a different acceptance rule).  

**Citation:**  
The failure of `form_core` in step 4, despite `shape_joint` being completed, confirms that `calibrate_bench` is a required prerequisite in this instance.

## Workflow
1. **[reuse skill: direct-tool-application | when: calibrate_bench is available in starting_stock | provides: form_core output]**  
   - If `calibrate_bench` is present in `starting_stock`, apply `form_core` directly using the shared atomic capability.  
2. **If calibrate_bench is missing:**  
   - Execute `calibrate_bench` first to satisfy the prerequisite for `form_core`.  
3. **Proceed with form_core execution** after prerequisite is met.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Constraints / Guardrails**  
- The input `calibrate_bench` must be explicitly present in `starting_stock` for direct application.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable to `form_core` when `calibrate_bench` is a prerequisite.
