---
name: dependency-fp10-r19
description: |
  Provisional Skill: Sequential Construction of Floor and Wall Components with Door Openings
---

### Provisional Skill: Sequential Construction of Floor and Wall Components with Door Openings

**Supported Rules:**  
1. **Dependent Processing Order:**  
   - `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (wall_solids) to establish foundational geometry.  
   - `resolve_door_positions` must occur before `cut_openings` to ensure openings align with modeled door locations.  
   - All intermediate outputs (e.g., `wall_solids`, `door_positions`) are prerequisites for `cut_openings` and final publication.  

2. **Publication Trigger:**  
   - Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in the inventory, as these are explicitly required by the work order's `complete_model` target.  

**Observations Establish:**  
- The trajectory validates that the sequence of operations (floor slabs → wall footprints → extruded walls → door positioning → openings) is functionally valid for this instance.  
- The `metric_mosaic` and `assembled_plan` from starting_stock are reused without additional processing, confirming they are not critical to the missing operations in this case.  

**Untested Possibilities:**  
- Alternative workflows might prioritize `stitch_sheets` or `calibrate_east_sheet` earlier, but the evidence here rules out such deviations since the required outputs (`wall_solids`, `door_positions`) were achieved without them.  
- A "never" rule cannot be asserted for `split_intersections` or `weld_endpoints`, as their absence does not invalidate the current sequence.  

**Reservations:**  
- This trajectory does not address scenarios requiring fragmented sheet calibration (`calibrate_east_sheet`, `calibrate_west_sheet`) or room boundary tracing (`trace_rooms`).  
- The reliance on `resolve_door_positions` assumes pre-existing door schedules, which may not generalize to all instances.  

**Applicability:**  
Valid for work orders requiring floor slabs, extruded walls, and door-opening cuts, provided starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_network`.  

**Citation:**  
Trajectory R19 (FP10) demonstrates the skill's efficacy, with `process_score` reaching 1.0 upon successful publication.
