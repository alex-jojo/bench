---
name: dependency-w01-r09
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules**  
The trajectory confirms that producing a qualified `product-nova` requires completing the following processing steps in sequence:  
1. `form_core` (core-forming station)  
2. `activate_joint` (joint-activation station)  
3. `shape_joint` (joint-shaping station)  
4. `assemble_unit` (assembly station)  
5. `calibrate_bench` (fixture calibration)  
6. `tune_unit` (tuning station)  
7. Final submission via `finish_work_order` tool.  

**Applicability**  
These steps were necessary to meet the target `product-nova` acceptance rules, as evidenced by the successful submission and the availability of all required outputs (`output:form_core`, `output:activate_joint`, etc.) prior to submission. The starting stock already included `output:treat_core`, implying it was a prerequisite but not part of the active workflow steps.  

**Unresolved Cases**  
- **Untested Possibility**: Could `calibrate_bench` be omitted if another calibration method (e.g., `inspect` tool) validates the fixture? The evidence does not test this.  
- **Alternative Paths**: The order of independent operations (e.g., `tune_unit` vs. `calibrate_bench`) might be reordered, but this was not validated in this instance.  

**Evidence-Ruled-Out Cases**  
- Repeating a completed operation (e.g., re-running `form_core`) would scrap the workpiece, as per the rules. This was avoided in the trajectory.  
- Submitting before all required outputs were completed (e.g., missing `output:assemble_unit`) would fail, but the trajectory shows all outputs were present at submission.  

**Constraints**  
- Work units and calls were used optimally (7/7 calls, 6/24 work units spent).  
- The `inspect` tool was not explicitly used, but its inferred role confirmed all prior steps via available outputs.  

This skill assumes the acceptance rules for `product-nova` require all listed outputs. Alternative explanations (e.g., conditional dependencies) remain plausible but untested.
