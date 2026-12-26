# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with walls, door openings, and room floors from source drawings, ensuring all required outputs are available before final publication.

## Possible Strategies
1. Calibrate source sheets into metric format (if required)
2. Build wall footprints and extrude to 3D solids
3. Resolve door opening positions in model coordinates
4. Cut openings into wall solids
5. Trace room boundaries and build floor slabs
6. Verify all components are in inventory before publication

## Retrieved Lessons
- **Mandatory sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish` (from `complete-model-sequence`)
- **Floor slabs dependency**: `build_floor_slabs` must occur after `trace_rooms` and before `publish` (from `dependency-fp06-r03`)
- **Opening resolution**: `resolve_door_positions` must precede `cut_openings` to ensure accurate openings (from `dependency-fp06-r10`)
- **Resource constraints**: Limited work units (12) require efficient processing order to avoid premature exhaustion

## Execution Checklist
1. **Calibrate source sheets** (if `assembled_plan` not in inventory):
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to create `east_metric`/`west_metric`
   - Run `stitch_sheets` to produce `assembled_plan`
2. **Build wall footprints**:
   - Execute `build_wall_footprints` to generate `wall_footprints`
3. **Extrude walls to 3D solids**:
   - Run `extrude_walls` to create `wall_solids`
4. **Resolve door positions**:
   - Use `resolve_door_positions` to produce `door_positions`
5. **Cut openings into walls**:
   - Execute `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`
6. **Trace room boundaries**:
   - Run `trace_rooms` to create `room_boundaries`
7. **Build floor slabs**:
   - Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`
8. **Final verification**:
   - Use `inspect` to confirm inventory contains: `walls_with_openings`, `room_boundaries`, `floor_slabs`
9. **Publish complete model**:
   - Execute `publish` when all required outputs are confirmed

## Cautions
- **Resource limits**: 12 work units available - prioritize critical steps (extrusion, calibration) early
- **Missing calibration**: If `assembled_plan` is missing, calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) are mandatory
- **Order dependency**: Cannot reorder critical steps (e.g., `extrude_walls` before `cut_openings`)
- **Redundant operations**: Avoid repeating steps - each tool is single-use
- **Submission requirement**: `publish` only valid when all required outputs (`walls_with_openings`, `room_boundaries`, `floor_slabs`) are confirmed

Current observations and environment feedback always override this skill.