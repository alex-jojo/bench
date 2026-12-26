# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms by tracing room boundaries and ensuring prerequisite processing steps are completed before final submission.

## Possible Strategies
1. Calibrate and stitch drawing fragments to create an assembled plan
2. Extract and process wall axes to form a coherent wall network
3. Trace enclosed rooms from the wall network
4. Build floor slabs using room boundaries as a prerequisite
5. Verify floor_slabs availability before submission

## Retrieved Lessons
- **Mandatory Floor Slab Construction** (dependency-fp01-r15): `build_floor_slabs` must execute before publication; missing slabs directly cause publication rejection
- **Dependency Chain Validation** (dependency-fp01-r06): Requires sequential processing of calibration → stitching → axis extraction → network formation → room tracing
- **Publication Precondition** (dependency-fp01-r03): Floor slabs are an explicit requirement in the work order's target; absence causes publication failure
- **Process Score Validation** (dependency-fp01-r12): Incremental process_score increases confirm valid step execution order

## Execution Checklist
1. **Calibrate Fragments**: Execute `calibrate_west_sheet` and `calibrate_east_sheet` to produce `west_metric` and `east_metric`  
   *(Required for `stitch_sheets`)*

2. **Assemble Plan**: Run `stitch_sheets` to create `assembled_plan`  
   *(Fuses fragments into a common coordinate system)*

3. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes`  
   *(Foundation for network processing)*

4. **Process Intersections**: Execute `split_intersections` to produce `split_axes`  
   *(Breaks axes at junctions for network formation)*

5. **Form Wall Network**: Run `weld_endpoints` to create `wall_network`  
   *(Connects wall segments into continuous paths)*

6. **Trace Rooms**: Use `trace_rooms` to generate `room_boundaries`  
   *(Identifies enclosed spaces from wall network)*

7. **Build Floor Slabs**: Execute `build_floor_slabs` to produce `floor_slabs`  
   *(Final deliverable requiring room boundaries as input)*

8. **Final Verification**: Use `inspect` to confirm `floor_slabs` is in available_outputs  
   *(Must occur before publication)*

9. **Submit Deliverable**: Use `publish` to export `floor_slabs`  
   *(Valid only when all required outputs are confirmed)*

## Cautions
- Do not execute `build_floor_slabs` until `room_boundaries` is confirmed
- Avoid repeating completed operations (e.g., recalibrating fragments)
- If any intermediate output is missing (e.g., `split_axes`), the workflow fails
- The process_score increments by 0.125 per valid step (validated in R12)
- Publication rejection directly confirms `floor_slabs` is a required output

Current observations and environment feedback always override this skill.