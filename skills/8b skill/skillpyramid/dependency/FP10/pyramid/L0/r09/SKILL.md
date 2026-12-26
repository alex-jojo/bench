---
name: dependency-fp10-r09
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule**: To complete a floor-plan model with scheduled door openings, the sequence `extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs` is necessary, but **cut_openings** must precede `build_floor_slabs` to generate `walls_with_openings`.  
**Applicability**: This rule applies when the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets`, and the target requires `complete_model` with door openings.  
**Unresolved Cases**: The trajectory failed at `publish`, likely due to missing `walls_with_openings` (required for `complete_model`). While `resolve_door_positions` produces `door_positions`, it does not directly create openings in walls.  
**Alternative Explanations**:  
1. The absence of `cut_openings` voids the need for `walls_with_openings`, which is critical for the final model.  
2. The order of operations might require `cut_openings` after `resolve_door_positions` to align openings with wall solids.  
**Cited Evidence**: Trajectory R09’s rejection at `publish` (process_score 0.6) confirms that `walls_with_openings` was absent, ruling out the possibility of completing the model without this step.
