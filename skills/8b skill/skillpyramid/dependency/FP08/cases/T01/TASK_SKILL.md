# Complete Model Assembly Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential execution of wall network creation, room boundary tracing, floor slab construction, and door/opening integration to achieve a complete architectural model.

## Possible Strategies
1. **Sheet Calibration**: Stitch and calibrate fragments to create an assembled plan with metric alignment.
2. **Wall Foundation**: Build wall footprints and weld endpoints to form a unified wall network.
3. **Structural Extrusion**: Generate full-height wall solids and define room boundaries.
4. **Floor Integration**: Construct floor slabs aligned with room boundaries.
5. **Opening Integration**: Resolve door positions and cut openings into wall solids.
6. **Final Publication**: Verify all required outputs before exporting the complete model.

## Retrieved Lessons
- **Calibration First**: Use `stitch_sheets`, `calibrate_east_sheet`, and `calibrate_west_sheet` to align fragments into `assembled_plan` and `metric_mosaic` (from retrieved skill `complete-model-assembly-chain`).
- **Wall Network Foundation**: `weld_endpoints` and `build_wall_footprints` must precede `extrude_walls` (from `dependency-fp08-r13`).
- **Floor Slabs Dependency**: `build_floor_slabs` requires `room_boundaries` from `trace_rooms` (from `dependency-fp08-r03`).
- **Door Openings Sequence**: `resolve_door_positions` must precede `cut_openings` to define opening coordinates (from `dependency-fp08-r16`).

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `stitch_sheets` to produce `assembled_plan`  
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`  
   - Apply `calibrate_mosaic` to create `metric_mosaic`  

2. **Extract Wall Axes**  
   - Execute `extract_wall_axes` to produce `wall_axes`  
   - Use `split_intersections` to generate `split_axes`  

3. **Build Wall Network**  
   - Run `weld_endpoints` to create `wall_network`  
   - Apply `build_wall_footprints` to produce `wall_footprints`  

4. **Extrude Walls**  
   - Use `extrude_walls` to generate `wall_solids`  

5. **Define Room Boundaries**  
   - Execute `trace_rooms` to produce `room_boundaries`  

6. **Construct Floor Slabs**  
   - Run `build_floor_slabs` to create `floor_slabs`  

7. **Resolve Door Positions**  
   - Use `resolve_door_positions` to generate `door_positions`  

8. **Cut Openings**  
   - Apply `cut_openings` to produce `walls_with_openings`  

9. **Final Verification**  
   - Inspect `available_outputs` to confirm `floor_slabs`, `wall_solids`, and `walls_with_openings` are present  
   - Use `publish` to export `complete_model`  

## Cautions
- **Strict Sequencing**: Missing steps like `trace_rooms` before `build_floor_slabs` invalidates the candidate (from `dependency-fp08-r13`).  
- **No Repeats**: Reusing completed steps like `weld_endpoints` wastes work units and voids progress.  
- **Resource Limits**: Monitor remaining calls (14) and work units (12) to avoid exceeding limits.  
- **Submission Condition**: Only invoke `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in inventory.  

Current observations and environment feedback always override this skill.