# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with walls, openings, rooms, and floor slabs from fragmented drawings, following required processing sequences.

## Possible Strategies
1. Process wall footprints → extrude walls → resolve door positions → cut openings
2. Trace rooms → build floor slabs
3. Calibrate fragments and assemble mosaic
4. Validate all required outputs before publication

## Retrieved Lessons
- **Wall Extrusion is Critical**: `extrude_walls` must precede `cut_openings` and `resolve_door_positions` (dependency-fp05-r19)
- **Floor Slabs are Required**: `build_floor_slabs` must be executed after room boundaries are defined (dependency-fp05-r03)
- **Sequential Processing**: Wall networks must be formed before door positioning (floor-plan-model-assembly)
- **Calibration Dependency**: `calibrate_east_sheet`/`calibrate_west_sheet` are required before `stitch_sheets` (floor-plan-model-assembly)

## Execution Checklist
1. **Wall Network Formation**:
   - `stitch_sheets` (requires `source_sheets` from starting_stock)
   - `extract_wall_axes` (produces `wall_axes`)
   - `split_intersections` (produces `split_axes`)
   - `weld_endpoints` (produces `wall_network`)

2. **Wall Construction**:
   - `build_wall_footprints` (requires `assembled_plan` from stitching)
   - `extrude_walls` (produces `wall_solids`; critical prerequisite for openings)

3. **Door Integration**:
   - `resolve_door_positions` (requires `wall_network` and `door_positions`)
   - `cut_openings` (requires `wall_solids` and `door_positions` to produce `walls_with_openings`)

4. **Room Definition**:
   - `trace_rooms` (requires `walls_with_openings` to produce `room_boundaries`)
   - `build_floor_slabs` (requires `room_boundaries` to produce `floor_slabs`)

5. **Calibration**:
   - `calibrate_east_sheet` (requires `source_sheets`)
   - `calibrate_west_sheet` (requires `source_sheets`)
   - `calibrate_mosaic` (requires `east_metric` and `west_metric` from calibration)

6. **Final Validation**:
   - `inspect` (confirm `floor_slabs`, `wall_solids`, `walls_with_openings`, `metric_mosaic` are available)
   - `publish` (only when all required outputs are confirmed in inventory)

## Cautions
- **Critical Order**: Repeating `extrude_walls` or `build_floor_slabs` voids the workflow
- **Resource Limits**: 12 work_units available - prioritize essential steps
- **Calibration Dependency**: Missing `east_metric`/`west_metric` prevents mosaic calibration
- **Submission Requirement**: `publish` fails if any required output (e.g., `floor_slabs`) is missing

Current observations and environment feedback always override this skill.