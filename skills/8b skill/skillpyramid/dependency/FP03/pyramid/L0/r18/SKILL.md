---
name: dependency-fp03-r18
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Applicability:** When starting_stock includes `assembled_plan`, `east_metric`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, and the target is to deliver a `complete_model` with scheduled door openings.  

**Supported Rules:**  
1. **Sequential Dependency:**  
   - `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish` is a validated sequence for achieving the required output.  
   - Each step’s output is a prerequisite for the next (e.g., `wall_solids` from `extrude_walls` is needed for `cut_openings`).  

2. **Critical Path:**  
   - The workflow prioritizes structural elements (`floor_slabs`, `wall_solids`) before addressing openings (`door_positions`, `walls_with_openings`).  

**Untested Possibilities:**  
- Alternative orderings (e.g., resolving door positions before extruding walls) may work in different contexts but are not validated here.  
- The role of `calibrate_mosaic` or `stitch_sheets` in this instance was bypassed, leaving their necessity unresolved.  

**Evidence-Ruled Out:**  
- Repeating steps (e.g., `build_wall_footprints` after `wall_solids` is created) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Skipping `resolve_door_positions` would leave `cut_openings` incomplete, as observed in the trajectory’s step 4.  

**Reservations:**  
- This sequence assumes the starting_stock includes all non-processed artifacts (e.g., `assembled_plan`). Variations with missing inputs may require adjustments.  
- The `publish` tool’s acceptance depends on all required outputs being present, as demonstrated in the terminal step.  

**Citation:** Trajectory R18 (FP03) confirms the sequence’s validity under the given conditions.
