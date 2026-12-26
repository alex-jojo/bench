# Wall Model with Openings Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Architectural modeling to deliver `walls_with_openings` by calibrating fragments, processing wall geometry, and cutting openings in sequence.  

## Possible Strategies  
1. **Fragment Calibration**: Ensure both east and west metrics are available via calibration.  
2. **Plan Assembly**: Stitch fragments into a unified plan.  
3. **Wall Geometry Processing**: Extract axes, split intersections, and form wall networks.  
4. **Wall Construction**: Build footprints, extrude to solids, and resolve door positions.  
5. **Finalize Openings**: Cut openings in wall solids and submit via `publish`.  

## Retrieved Lessons  
- **floor-plan-model-assembly-workflow**: Emphasizes sequential calibration, stitching, and wall-axis processing as prerequisites for openings.  
- **dependency-fp11-r17**: Highlights that `extrude_walls` and `resolve_door_positions` are mandatory for `cut_openings`, and redundant steps like `build_floor_slabs` should be omitted.  
- **dependency-fp11-r05**: Confirms the required sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.  

## Execution Checklist  
1. **Calibrate Missing Fragments**  
   - Use `calibrate_east_sheet` to produce `east_metric` (if not in starting_stock).  
   - Confirm `west_metric` is already present per starting_stock.  

2. **Stitch Fragments**  
   - Run `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.  

3. **Extract and Process Wall Axes**  
   - Use `extract_wall_axes` to get `wall_axes`.  
   - Apply `split_intersections` to produce `split_axes`.  
   - Run `weld_endpoints` to form `wall_network`.  

4. **Trace Rooms (if needed)**  
   - Use `trace_rooms` to identify `room_boundaries` (optional, skip if not required for downstream steps).  

5. **Build and Extrude Walls**  
   - Execute `build_wall_footprints` to generate wall footprints.  
   - Run `extrude_walls` to produce `wall_solids`.  

6. **Resolve Door Positions**  
   - Use `resolve_door_positions` to map openings to model coordinates (`door_positions`).  

7. **Cut Openings**  
   - Apply `cut_openings` to `wall_solids` using `door_positions`, producing `walls_with_openings`.  

8. **Submit Deliverable**  
   - Confirm `walls_with_openings` is in inventory.  
   - Use `publish` to end the work order.  

## Cautions  
- **Calibration First**: Do not stitch fragments without completing `calibrate_east_sheet` if `east_metric` is missing.  
- **No Redundant Steps**: Skip `build_floor_slabs` and `trace_rooms` unless required by a different deliverable.  
- **Sequential Dependencies**: `extrude_walls` must precede `resolve_door_positions`, and both must precede `cut_openings`.  
- **Inventory Checks**: Publication fails if `walls_with_openings` is not confirmed in inventory. Repeating operations voids the candidate.  

Current observations and environment feedback always override this skill.