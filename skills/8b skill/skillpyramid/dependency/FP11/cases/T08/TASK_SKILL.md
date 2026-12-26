# Floor Slab Construction Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by assembling fragmented drawings, calibrating coordinates, tracing room boundaries, and generating slabs through sequential processing.

## Possible Strategies
1. Assemble fragmented source_sheets into a unified plan using calibration and stitching
2. Extract and split wall axes to create a coherent wall network
3. Trace enclosed rooms from the wall network
4. Build floor slabs using room boundaries as a guide
5. Publish the final deliverable once all slabs are confirmed

## Retrieved Lessons
- **Calibration First**: Must calibrate both fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) before stitching (`stitch_sheets`) to create `assembled_plan` (dependency-fp11-r01)
- **Network Prerequisite**: `weld_endpoints` must complete before `trace_rooms` to ensure wall connectivity (dependency-fp11-r13)
- **Sequential Dependency**: `build_floor_slabs` requires explicit execution after room boundaries are traced (dependency-fp11-r07)
- **Inventory Validation**: Always verify `floor_slabs` is present before using `publish` (dependency-fp11-r02)

## Execution Checklist
1. **Calibrate Fragments**  
   - Ensure `east_metric` and `west_metric` are available  
   - Execute: `calibrate_west_sheet`, `calibrate_east_sheet`  
   - Verify: `east_metric` and `west_metric` in inventory  

2. **Assemble Plan**  
   - Confirm fragments are calibrated  
   - Execute: `stitch_sheets`  
   - Verify: `assembled_plan` in inventory  

3. **Extract Wall Axes**  
   - Use assembled plan as input  
   - Execute: `extract_wall_axes`  
   - Verify: `wall_axes` in inventory  

4. **Split Intersections**  
   - Process axes at crossings  
   - Execute: `split_intersections`  
   - Verify: `split_axes` in inventory  

5. **Weld Endpoints**  
   - Create continuous wall network  
   - Execute: `weld_endpoints`  
   - Verify: `wall_network` in inventory  

6. **Trace Rooms**  
   - Identify enclosed spaces from wall network  
   - Execute: `trace_rooms`  
   - Verify: `room_boundaries` in inventory  

7. **Build Floor Slabs**  
   - Generate slabs using room boundaries  
   - Execute: `build_floor_slabs`  
   - Verify: `floor_slabs` in inventory  

8. **Publish Deliverable**  
   - Confirm `floor_slabs` is present  
   - Execute: `publish`  
   - Verify: Task completion and submission  

## Cautions
- **Missing Calibration**: If `east_metric`/`west_metric` are absent, stitching will fail  
- **Order Dependency**: Skipping `weld_endpoints` will invalidate room tracing  
- **Redundant Steps**: Do not execute `build_floor_slabs` before room boundaries are traced  
- **Inventory Check**: Always inspect before publishing to confirm `floor_slabs` is present  

Current observations and environment feedback always override this skill.