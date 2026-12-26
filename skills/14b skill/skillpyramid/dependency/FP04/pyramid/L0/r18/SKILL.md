---
name: dependency-fp04-r18
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Wall Network Preparation**  
   - *Applicability*: Splitting axes (`split_intersections`) and welding endpoints (`weld_endpoints`) are required to form a coherent wall network (`wall_network`).  
   - *Observations*: Trajectory R18 successfully executed these steps, confirming their role in structuring walls.  
   - *Untested Possibility*: Whether `split_intersections` can be skipped if `wall_axes` already contain junction data.  

2. **Wall Footprint to Solids**  
   - *Applicability*: Building wall footprints (`build_wall_footprints`) and extruding walls (`extrude_walls`) are mandatory for generating `wall_solids`.  
   - *Observations*: R18 completed these steps, but `walls_with_openings` (requiring `cut_openings`) was never produced.  
   - *Evidence Rules Out*: Publication without `walls_with_openings` (as seen in R18's failed `publish`).  

3. **Room Boundaries and Floors**  
   - *Applicability*: Tracing rooms (`trace_rooms`) is necessary for `room_boundaries`, but `floor_slabs` (from `build_floor_slabs`) is untested in this trajectory.  
   - *Observations*: R18 included `trace_rooms` but did not attempt `build_floor_slabs`, leaving floor completion unresolved.  

**Unresolved Cases**  
- The required `complete_model` likely depends on both `floor_slabs` and `walls_with_openings`, but their dependencies (e.g., `resolve_door_positions` for openings) were untested in R18.  
- Alternative explanations for publication failure include missing `metric_mosaic` calibration or incomplete `assembled_plan` registration.  

**Citations**  
- Trajectory R18 steps 1–5 confirm wall-network and room-boundary processing but omit door-positioning and floor-slab steps.  
- The failed `publish` (step 6) validates that `walls_with_openings` and `floor_slabs` are required for acceptance.  

**Preservation of Alternatives**  
- `build_floor_slabs` might depend on `room_boundaries` (as in R18) or `metric_mosaic` calibration.  
- `cut_openings` could require `door_positions` (untested) or direct input from `wall_solids`.
