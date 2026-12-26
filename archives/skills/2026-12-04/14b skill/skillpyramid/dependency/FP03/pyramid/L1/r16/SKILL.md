---
name: dependency-fp03-r16
description: |
  Provisional Skill: **Wall Opening Preparation Workflow** with shared calibration workflow
---

### Provisional Skill: **Wall Opening Preparation Workflow**

**Supported Rules:**  
- To produce `walls_with_openings`, the sequence **`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`** is required.  
  - *Evidence:* Trajectory **R16** successfully used this sequence, with each step’s output (`wall_footprints`, `wall_solids`, `door_positions`, `walls_with_openings`) confirmed in the inventory before submission.  
- `resolve_door_positions` must precede `cut_openings` to ensure openings are located in model coordinates.  
  - *Observation:* In R16, `door_positions` was available in the inventory before `cut_openings` was executed.  

**Applicability:**  
- This workflow applies when the starting inventory includes `wall_network` (as in R16) but lacks `walls_with_openings`.  
- Assumes `build_wall_footprints` is necessary to generate `wall_footprints` for `extrude_walls`, even if `wall_network` exists.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` bypass `build_wall_footprints` if `wall_footprints` are already implied by `wall_network`?  
- **Ruled Out:** No evidence supports skipping `resolve_door_positions` or reordering it after `cut_openings` (R16’s success depends on its prior execution).  

**Alternative Explanations:**  
- The need for `build_wall_footprints` might stem from instance-specific rules (e.g., `wall_network` being a low-resolution proxy for `wall_footprints`).  
- Other paths to `door_positions` (e.g., direct calculation from `assembled_plan`) are not excluded by this trajectory.  

**Trajectory Reference:**  
- R16’s steps 1–4 confirm the workflow, with `publish` executed only after `walls_with_openings` was confirmed.

[reuse skill: calibrate-stitch-process-axes-trace-build | when: pre-processing floor slabs and room boundaries | provides: calibrated fragments, processed axes, room boundaries]
