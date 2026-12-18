---
name: dependency-fp01-r11
description: |
  Provisional Skill: **Wall Openings Require Extruded Wall Solids**
---

### Provisional Skill: **Wall Openings Require Extruded Wall Solids**

**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. This is evidenced by the trajectory's failure to include `extrude_walls` or `cut_openings` in the workflow, resulting in the absence of `walls_with_openings` at submission.  
2. **Calibration and Stitching Alone Insufficient:** Calibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching them (`stitch_sheets`) generate `assembled_plan` but do not address wall geometry. This aligns with the rejection of the final `publish` step, as the required output `walls_with_openings` was never created.  

**Unresolved Cases:**  
- **Alternative Pathways:** It remains untested whether `walls_with_openings` could be generated without `wall_solids` (e.g., via direct modeling). However, the tool `cut_openings` explicitly requires `wall_solids` as input, ruling out this possibility in this instance.  
- **Dependency Order:** The trajectory does not confirm whether `extract_wall_axes` or `resolve_door_positions` are prerequisites for `cut_openings`, but their absence here does not invalidate the core rule about `wall_solids`.  

**Citation:**  
- **Trajectory R11** (FP01): The missing `extrude_walls` and `cut_openings` steps directly caused the publication rejection, confirming the necessity of `wall_solids` for `walls_with_openings`.  
- **Tool Constraints:** The `cut_openings` tool’s dependency on `wall_solids` (as per its description) invalidates alternative explanations for the failure.  

**Applicability:**  
This rule applies to workflows requiring `walls_with_openings` as a deliverable. It does not preclude other scenarios where `wall_solids` might be bypassed, but in this instance, the evidence definitively rules out such alternatives.
