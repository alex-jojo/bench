---
name: dependency-fp08-r18
description: |
  Skill: Wall and Floor Completion Requires Door Openings and Floor Slabs
---

### Skill: Wall and Floor Completion Requires Door Openings and Floor Slabs  
**Applicability**: When extruding walls to produce `wall_solids`, subsequent steps must include resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`) to fulfill the `complete_model` requirement. Building floor slabs (`build_floor_slabs`) is also mandatory.  

**Observations**:  
- Trajectory R18 achieved `wall_solids` but failed to publish due to missing `floor_slabs` and `walls_with_openings`.  
- The `publish` step was rejected, confirming that `complete_model` requires all scheduled door openings and floor slabs.  
- The sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` is valid but incomplete without door/opening steps.  

**Untested Possibility**:  
- Could `resolve_door_positions` and `cut_openings` be optional if door placements are inferred from `assembled_plan`?  
- Could `build_floor_slabs` be omitted if floors are implied by `metric_mosaic`?  

**Evidence Rules Out**:  
- The rejection of `publish` in R18 confirms that `floor_slabs` and `walls_with_openings` are explicitly required for `complete_model`.  
- Missing `door_positions` (a prerequisite for `cut_openings`) invalidates the workflow, as no tool in the trajectory addressed door scheduling.  

**Alternative Explanations**:  
- The absence of `resolve_door_positions` might stem from unrecorded prior steps (e.g., pre-existing door data).  
- `build_floor_slabs` could be redundant if floors are derived from `metric_mosaic`, but this is unverified.  

**Provisional Rule**:  
After extruding walls (`wall_solids`), always execute `resolve_door_positions → cut_openings → build_floor_slabs` before publishing. This pattern aligns with R18’s failure and ensures compliance with the `complete_model` requirement.
