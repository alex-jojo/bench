---
name: dependency-fp04-r18
description: |
  Provisional Skill: **Missing Floor Slabs and Door Openings Invalidate Publication**
---

### Provisional Skill: **Missing Floor Slabs and Door Openings Invalidate Publication**

**Supported Rules:**  
1. **Floor Slabs are Required:** The `build_floor_slabs` tool must be executed to produce `floor_slabs`, as its absence in the inventory directly correlates with the publication rejection.  
2. **Door Openings are Required:** The `cut_openings` and `resolve_door_positions` tools must be used to generate `walls_with_openings` and `door_positions`, as these are critical for a complete model but were not included in the trajectory.  
3. **Order Dependency:** Steps like `trace_rooms` and `extrude_walls` are prerequisites for `cut_openings`, but their execution alone is insufficient without downstream operations.  

**Applicability:**  
This rule applies to work orders requiring `complete_model` as the deliverable, where starting_stock includes `assembled_plan`, `metric_mosaic`, and `wall_axes`. The trajectory demonstrates that omitting `build_floor_slabs`, `cut_openings`, and `resolve_door_positions` results in a failed publication.  

**Unresolved Cases:**  
- **Alternative Calibration Paths:** The presence of `metric_mosaic` in starting_stock suggests calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) may have been completed externally, but this is unverified.  
- **Redundant Steps:** The sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls` is valid, but its necessity for `complete_model` remains untested without further evidence.  

**Evidence-Ruled Out:**  
- The absence of `floor_slabs` and `walls_with_openings` in the final inventory definitively invalidates the publication, confirming these outputs are mandatory.  
- The trajectory’s success score (`0.55`) reflects incomplete processing, not a failure of individual steps, highlighting the need for all required outputs.  

**Untested Possibility:**  
A scenario where `metric_mosaic` alone satisfies calibration requirements, bypassing `calibrate_east_sheet`/`calibrate_west_sheet`, remains unexplored. However, the trajectory’s starting_stock already includes `metric_mosaic`, so this is not critical to the current instance.  

**Citation:** Trajectory `R18` (FP04) observes publication rejection due to missing `floor_slabs` and `walls_with_openings`, confirming their necessity.
