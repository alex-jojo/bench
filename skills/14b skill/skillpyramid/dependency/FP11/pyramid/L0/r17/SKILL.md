---
name: dependency-fp11-r17
description: |
  Provisional Skill: Wall Model Assembly
---

### Provisional Skill: Wall Model Assembly

**Supported Rules**  
1. **Required Processing Chain for `walls_with_openings`**  
   - *Observations from Trajectory R17*:  
     - `walls_with_openings` requires `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) as inputs to `cut_openings`.  
     - The trajectory failed to execute `extrude_walls` or `resolve_door_positions`, leaving `walls_with_openings` unproduced.  
   - *Applicability*:  
     - `extrude_walls` must precede `cut_openings` to generate wall solids with openings.  
     - `resolve_door_positions` is required to map openings to model coordinates before cutting.  

2. **Redundant Steps in Trajectory R17**  
   - *Observations*:  
     - `build_floor_slabs` (step 7) was executed but does not contribute to `walls_with_openings`.  
     - `trace_rooms` and `stitch_sheets` were completed but are unrelated to the final deliverable.  
   - *Applicability*:  
     - Steps unrelated to the target output (`walls_with_openings`) should be omitted to minimize calls.  

**Unresolved Cases**  
- *Untested Possibility*: Could `extrude_walls` be skipped if `wall_solids` are already in `starting_stock`?  
  - *Evidence*: The `starting_stock` for R17 included only `east_metric` and `source_sheets`, not `wall_solids`.  
- *Ruled-Out Possibility*: Can `walls_with_openings` be produced without `cut_openings`?  
  - *Evidence*: The task failed when `publish` was called before `cut_openings` was executed.  

**Trajectory Citations**  
- R17: `process_score` stagnated at 0.545 after step 7, indicating incomplete processing for the target.  
- R17: `publish` was rejected due to missing `walls_with_openings` in `available_outputs`.  

**Alternative Explanations**  
- If `wall_solids` were pre-existing in `starting_stock`, `extrude_walls` could be skipped.  
- If `resolve_door_positions` were unnecessary (e.g., openings were pre-defined), `cut_openings` might proceed directly from `wall_solids`.  

**Actionable Insight**  
To achieve `walls_with_openings`, prioritize:  
1. `extrude_walls` → `resolve_door_positions` → `cut_openings`  
2. Avoid redundant steps like `build_floor_slabs` unless required by a different deliverable.
