---
name: dependency-w07-r04
description: |
  Provisional Skill: Direct Shaping of Activated Joints
---

### Provisional Skill: Direct Shaping of Activated Joints

**Established Rule:**  
When the required output is `output:shape_joint` and `output:activate_joint` is present in starting_stock, the `shape_joint` tool can be applied directly to produce the required output without intermediate steps. The trajectory confirms this path succeeds with minimal calls (inspect → shape_joint → inspect → submit).

**Observations:**  
- The initial `inspect` confirmed `output:activate_joint` was available.  
- Applying `shape_joint` immediately generated `output:shape_joint`, fulfilling the target.  
- No calibration, core-treatment, or assembly steps were needed for this specific goal.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The need for `calibrate_bench`, `treat_core`, or `assemble_unit` in this specific scenario. These tools were available but unused, and their absence did not prevent success.  
- **Untested:** Whether other tools (e.g., `tune_unit`, `package_unit`) might be required in different configurations or if `shape_joint` depends on prerequisites not present here (e.g., a calibrated fixture).  

**Limitations:**  
This single example does not establish that `shape_joint` *always* bypasses intermediate steps. Alternative explanations (e.g., `calibrate_bench` might be optional here) remain plausible without further evidence.
