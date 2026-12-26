# Complete Architectural Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically construct a complete architectural model with floor slabs, walls, and door openings by integrating fragmented source sheets, calibrating fragments, resolving geometric relationships, and validating outputs.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east/west fragments and stitch into a common frame to form an assembled plan.
2. **Wall Network Creation**: Extract axes, split intersections, and weld endpoints to form a unified wall network.
3. **Room Boundary Tracing**: Use the wall network to identify enclosed rooms and their boundaries.
4. **Structural Construction**: 
   - Extrude walls into full-height solids
   - Build floor slabs based on room boundaries
5. **Door Integration**: 
   - Resolve door positions using wall geometry
   - Cut openings in wall solids at resolved positions
6. **Final Validation**: Confirm all required outputs are present before submission.

## Retrieved Lessons
- **Calibration First**: East/west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitched (`stitch_sheets`) before proceeding.
- **Wall Network Dependency**: Wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and welded endpoints (`weld_endpoints`) are prerequisites for room tracing.
- **Sequential Construction**: 
  - Walls must be extruded (`extrude_walls`) before rooms are traced (`trace_rooms`)
  - Floor slabs (`build_floor_slabs`) require completed room boundaries
  - Door positions (`resolve_door_positions`) must precede wall openings (`cut_openings`)
- **Critical Output Check**: Missing `floor_slabs` or `walls_with_openings` will void the candidate (as seen in dependency-fp03-r02).

## Execution Checklist
- **Initial Calibration**:
  - Use `calibrate_east_sheet` and `calibrate_west_sheet` if `east_metric`/`west_metric` not present
  - Execute `stitch_sheets` to create `assembled_plan` from source sheets
- **Wall Network Formation**:
  - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`
- **Room Boundary Identification**:
  - Execute `trace_rooms` using `wall_network` to generate `room_boundaries`
- **Structural Construction**:
  - Perform `extrude_walls` to create `wall_solids`
  - Build `floor_slabs` using `room_boundaries` and `wall_solids`
- **Door Integration**:
  - Resolve door positions with `resolve_door_positions` using `room_boundaries` and `wall_solids`
  - Cut openings with `cut_openings` using `door_positions` and `wall_solids` to produce `walls_with_openings`
- **Final Validation**:
  - Inspect inventory with `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present
  - Submit with `publish` only when all required outputs are available

## Cautions
- **Resource Constraints**: 12 work units available - prioritize critical steps (wall extrusion, door resolution) first
- **Dependency Chain**: Missing any intermediate output (e.g., `wall_network`) will void the candidate
- **No Repeats**: Cannot re-execute completed operations like `calibrate_east_sheet` after `stitch_sheets`
- **Submission Requirement**: `publish` is only valid when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are all in `available_outputs`

Current observations and environment feedback always override this skill.