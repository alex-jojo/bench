---
name: dependency-fp04-r08
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Established Rules from Observations (Trajectory R08):**  
- **Prerequisite Dependency Chain**:  
  `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → **`extrude_walls`** → **`cut_openings`** → **`resolve_door_positions`** → `publish`.  
  *Observations confirm that `resolve_door_positions` failed when attempted before `extrude_walls` and `cut_openings` (steps 1–6). The required output `walls_with_openings` depends on `cut_openings`, which was never executed in this trajectory.*  

- **Critical Missing Link**:  
  The trajectory omitted **`extrude_walls`** (produces `wall_solids`) and **`cut_openings`** (produces `walls_with_openings`), which are required to generate the deliverable. The attempt to call `resolve_door_positions` (step 6) failed because it likely depends on `wall_solids` (from `extrude_walls`) to locate openings in model coordinates.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - `resolve_door_positions` cannot be executed without prior completion of `extrude_walls` and `cut_openings`.  
  - The trajectory’s failure confirms that skipping `extrude_walls`/`cut_openings` invalidates the workflow for `walls_with_openings`.  

- **Untested**:  
  - Whether reordering `resolve_door_positions` after `cut_openings` would succeed.  
  - Whether alternative paths (e.g., using `build_wall_footprints` instead of `extrude_walls`) could achieve `walls_with_openings`.  

**Alternative Explanations Preserved**:  
- The failure in step 6 might also stem from incomplete calibration (e.g., missing `calibrate_east_sheet`/`calibrate_west_sheet` before `stitch_sheets`), but these were not explicitly ruled out by the observations.  
- The dependency graph for `resolve_door_positions` remains partially unresolved; it could theoretically depend on `assembled_plan` or `metric_mosaic` instead of `wall_solids`.  

**Applicability**:  
This skill applies to tasks requiring `walls_with_openings` in workflows involving fragmented drawings. Future steps must prioritize completing `extrude_walls` → `cut_openings` before attempting to resolve door positions or publish.
