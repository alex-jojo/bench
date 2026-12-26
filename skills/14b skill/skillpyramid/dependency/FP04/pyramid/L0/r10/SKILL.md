---
name: dependency-fp04-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow
---

### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules**  
1. **Wall Network Initialization**: `weld_endpoints` must precede wall footprint operations to establish connected wall segments (`wall_network`).  
   - Observed in trajectory R10: `weld_endpoints` (step 1) generated `wall_network`, enabling subsequent `build_wall_footprints` (step 2).  

2. **Wall Solids Dependency Chain**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `walls_with_openings`.  
   - Trajectory R10 confirmed this sequence (steps 2 → 3 → 7), with `wall_solids` (step 3 output) serving as input for `cut_openings` (step 7).  

3. **Room Boundaries and Floor Slabs**:  
   - `trace_rooms` (step 4) must occur after `extrude_walls` to define room enclosures, enabling `build_floor_slabs` (step 5) to align slabs with room boundaries.  

4. **Door Positioning**:  
   - `resolve_door_positions` (step 6) requires `wall_solids` (from step 3) and `room_boundaries` (from step 4) to map openings accurately.  

**Applicability**  
- This workflow applies when starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes` (as in R10).  
- Assumes `metric_mosaic` and `source_sheets` are pre-calibrated, avoiding need for `calibrate_east_sheet`/`calibrate_west_sheet`.  

**Unresolved Cases**  
- **Alternative Sequences**: Could `trace_rooms` be deferred until after `cut_openings`? Trajectory R10 does not test this.  
- **Redundant Steps**: Are `split_axes`/`wall_axes` required for `build_floor_slabs`? The trajectory assumes they are pre-existing but does not validate their necessity for slab generation.  

**Evidence**  
- Trajectory R10 (success): Confirmed dependencies for `complete_model` via the observed sequence.  
- Failed episodes (not shown) might reveal conflicts if `cut_openings` is attempted without `door_positions` or if `weld_endpoints` is skipped.  

**Preservation of Alternatives**  
- Other calibration steps (e.g., `calibrate_mosaic`) are not tested here and may be optional depending on starting_stock.  
- Reordering `resolve_door_positions` and `cut_openings` might be valid if door data is precomputed.
