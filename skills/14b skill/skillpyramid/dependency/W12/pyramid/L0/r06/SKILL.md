---
name: dependency-w12-r06
description: |
  Provisional Skill: Calibrate Fixture Output Workflow
---

### Provisional Skill: Calibrate Fixture Output Workflow

**Supported Rules & Observations**  
- To produce `output:calibrate_bench`, the trajectory confirms the sequence:  
  1. `activate_joint` (creates `output:activate_joint`)  
  2. `shape_joint` (creates `output:shape_joint`)  
  3. `calibrate_bench` (creates `output:calibrate_bench`)  
- Submission via `finish_work_order` is valid when the target matches the required output (`output:calibrate_bench`).  

**Applicability**  
- This sequence is **required** given the starting_stock had no prior processing and the target was a local order for `output:calibrate_bench`.  
- Reuse of intermediate outputs (`output:activate_joint`, `output:shape_joint`) is mandatory for `calibrate_bench` in this context.  

**Unresolved Cases**  
- **Untested possibility**: Could `calibrate_bench` bypass `activate_joint`/`shape_joint` if starting_stock already included pre-processed joints? (Not ruled out by this evidence.)  
- **Ruled out**: The trajectory confirms that repeating or reordering steps (e.g., calibrating before shaping) would scrap the workpiece, as observed in the irreversible failure prevention mechanism.  

**Alternative Explanations**  
- The dependency chain might vary if starting_stock included pre-formed joints or if the acceptance rule allowed partial reuse. This example does not generalize to all instances.
