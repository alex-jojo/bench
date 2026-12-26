---
name: dependency-fp12-r18
description: |
  Wall Openings Workflow with Reuse of Door Positioning
---

### Provisional Skill: Wall Openings Workflow with Reuse of Door Positioning  
**Supported Rules:**  
1. **Sequential Dependency:** To produce `walls_with_openings`, the following steps must occur in order:  
   - `build_wall_footprints` → `extrude_walls` → [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions] → `cut_openings`.  
   - This sequence ensures wall solids (`wall_solids`) are generated before door positions are resolved and openings are cut.  

2. **Inventory Prerequisites:**  
   - Starting stock must include `assembled_plan`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network` (as seen in trajectory R18).  
   - Intermediate outputs like `wall_solids` and `door_positions` are required for `cut_openings`.  

**Applicability:**  
- Valid for tasks requiring `walls_with_openings` as the deliverable.  
- Assumes starting stock includes foundational outputs (e.g., `assembled_plan`, `wall_network`).  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_network` (from starting stock) replace `build_wall_footprints`? The trajectory rules out this possibility, as `build_wall_footprints` was executed and `wall_solids` was produced, suggesting it is a mandatory step.  
- **Tool Redundancy:** Tools like `trace_rooms` or `stitch_sheets` (present in starting stock) were not used, implying they are not required for this workflow.  

**Citation:**  
- Trajectory R18 demonstrates successful completion via the above steps, with `walls_with_openings` achieved after `cut_openings`.  
- No irreversible failures or voided candidates occurred, validating the sequence.  

**Note:** This skill does not generalize to all instances (e.g., workflows without `wall_network` or requiring calibration steps).
