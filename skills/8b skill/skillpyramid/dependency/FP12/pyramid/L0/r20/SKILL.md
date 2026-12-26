---
name: dependency-fp12-r20
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is a required sequence to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When `wall_footprints` and `floor_slabs` are present in starting_stock, these steps are mandatory to produce walls with openings.  
   - *Unresolved Case:* No evidence rules out alternative wall construction paths (e.g., using `split_intersections` or `weld_endpoints` first), but this trajectory validates the direct hierarchy.  

2. **Door Position Resolution Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to enable accurate opening placement.  
   - *Applicability:* Validated by trajectory R20, where `door_positions` was available before `walls_with_openings`.  
   - *Untested Possibility:* Could `cut_openings` operate without resolved door positions? This trajectory rules out success in this case, but other contexts might vary.  

3. **Publication Trigger:**  
   - `publish` requires `assembled_plan`, `floor_slabs`, `walls_with_openings`, and `metric_mosaic` (from starting_stock).  
   - *Applicability:* Confirmed by R20’s terminal step, where all required artifacts were present.  
   - *Alternative Explanation:* If `metric_mosaic` were missing, publication would fail, but this instance’s success validates the dependency.  

**Observations from R20:**  
- The sequence of operations (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) achieved a score of 1.0, indicating full compliance with the work order’s requirements.  
- No irreversible failures occurred, and all intermediate outputs were reused efficiently.  

**Limitations:**  
- This skill applies only to instances with starting_stock including `assembled_plan`, `floor_slabs`, and `metric_mosaic`.  
- The absence of `wall_axes` or `split_axes` in the required outputs means this skill does not address axis-based workflows.  
- The trajectory does not test parallelism or alternative tool combinations (e.g., `stitch_sheets` instead of `assembled_plan`).  

**Citation:** Trajectory R20 (FP12) demonstrates the validated sequence, while untested possibilities (e.g., omitting `resolve_door_positions`) are excluded by the observed success.
