---
name: dependency-fp04-r09
description: |
  Provisional Skill: Floor-Plan Model Completion
---

### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- **Required Operations**: To deliver `complete_model`, both `floor_slabs` and `walls_with_openings` must be present in the inventory.  
  - `floor_slabs` is produced by `build_floor_slabs` (confirmed in trajectory R09, step 5).  
  - `walls_with_openings` requires:  
    1. `extrude_walls` (produces `wall_solids`)  
    2. `cut_openings` (applied to `wall_solids` with `door_positions`).  
  - These steps were **untested** in trajectory R09, leading to `publish` rejection (observed in step 7).  

**Applicability**  
- The trajectory confirms that `resolve_door_positions` (step 6) is insufficient without `extrude_walls` and `cut_openings`.  
- The evidence **rules out** completing the deliverable without `walls_with_openings`, but does **not confirm** whether `extrude_walls` and `cut_openings` are the only valid path (alternative workflows untested).  

**Unresolved Cases**  
- No evidence confirms whether `extrude_walls` depends on `wall_network` (produced in step 3) or if `cut_openings` requires `door_positions` (produced in step 6).  
- Trajectory R09 does not test if `assembled_plan` or `metric_mosaic` (starting_stock) could bypass steps like `extract_wall_axes` or `split_intersections`.  

**Cited Observations**  
- Trajectory R09 failed `publish` despite having `floor_slabs` and `door_positions` (step 6), confirming `walls_with_openings` was missing.  
- Process score stagnated at 0.6, indicating incomplete deliverable requirements.  

**Preserved Alternatives**  
- Other workflows (e.g., reordering `resolve_door_positions` before `extrude_walls`) remain untested.  
- No rule excludes using `wall_footprints` (unmentioned in trajectory) as an alternative to `wall_network`.
