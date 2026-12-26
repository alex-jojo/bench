---
name: dependency-fp08-r09
description: |
  Provisional Skill: **Extrude Walls Before Cutting Openings**
---

### Provisional Skill: **Extrude Walls Before Cutting Openings**

**Supported Rules**:  
- To produce `walls_with_openings`, **`extrude_walls` must be executed before `cut_openings`**.  
  - *Observation*: In trajectory **R09**, `cut_openings` was never called, and `walls_with_openings` was absent from `available_outputs` at submission. The required `wall_solids` (input for `cut_openings`) were never generated, as `extrude_walls` was not executed.  
  - *Inference*: The failure to submit the deliverable (`publication_rejected`) confirms that `walls_with_openings` is required for `complete_model`, and this depends on `extrude_walls` → `cut_openings`.  

**Applicability**:  
- This rule applies when the target deliverable includes **walls with scheduled door openings**.  
- Required sequence:  
  `build_wall_footprints` → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` → `cut_openings` (produces `walls_with_openings`).  

**Unresolved Cases**:  
- Whether `extrude_walls` can be skipped if `wall_solids` are already present in `starting_stock` (not tested here).  
- Whether alternative workflows (e.g., reordering `trace_rooms` or `build_floor_slabs`) could avoid this dependency (not ruled out by evidence).  

**Cited Trajectory**:  
- **R09**: Missing `extrude_walls` → missing `wall_solids` → `cut_openings` never executed → `walls_with_openings` absent → `publish` failed.
