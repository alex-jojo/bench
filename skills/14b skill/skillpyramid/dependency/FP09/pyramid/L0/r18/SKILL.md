---
name: dependency-fp09-r18
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Sequential Processing**:  
   - *build_floor_slabs* must precede *extrude_walls* (observed in R18: floor slabs created before wall solids).  
   - *resolve_door_positions* must precede *cut_openings* (door positions resolved before openings were cut in R18).  

2. **Inventory Dependencies**:  
   - *build_wall_footprints* is required to generate *wall_solids* (R18 used wall_footprints → extrude_walls → walls_with_openings).  
   - *assembled_plan* and *wall_network* (from starting_stock) bypass the need for *stitch_sheets* or *weld_endpoints*.  

3. **Publication Requirements**:  
   - *walls_with_openings* and *floor_slabs* are mandatory for *publish* (R18 submitted after both were confirmed).  

**Applicability**  
- This sequence applies when starting_stock includes *assembled_plan*, *wall_network*, and *room_boundaries* (as in R18).  
- *calibrate_east_sheet*/*calibrate_west_sheet* are unnecessary if *east_metric*/*west_metric* are already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could *trace_rooms* or *split_intersections* be skipped if *room_boundaries* and *split_axes* are already in starting_stock?  
- **Evidence-Ruled Out**: *stitch_sheets* is redundant if *assembled_plan* is preloaded (as in R18).  

**Cited Trajectory**  
- R18: Confirmed steps [build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish] with task_success = true.  

**Alternative Explanations Preserved**  
- Other paths (e.g., using *split_intersections* instead of preloaded *split_axes*) are not invalidated by this trajectory.
