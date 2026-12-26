# Complete Model with Door Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with validated door openings by sequentially building structural components, calibrating drawings, resolving door positions, and verifying all required outputs before final publication.

## Possible Strategies
1. Construct foundational wall structures and floor slabs
2. Calibrate drawing fragments and assemble plan
3. Resolve door positions in model coordinates
4. Cut openings in wall solids using resolved positions
5. Validate all required outputs for complete_model

## Retrieved Lessons
- **Floor Slabs Requirement**: Must execute `build_floor_slabs` before `publish` (dependency-fp06-r03)
- **Door Position Dependency**: `resolve_door_positions` must precede `cut_openings` and `publish` (sequential-wall-prep-with-door-validation)
- **Prerequisite Enforcement**: Validate `wall_solids` and `assembled_plan` before door resolution (resolve-door-positions-before-publication)
- **Sequential Workflow**: Extrude walls before openings, trace rooms after openings (dependency-fp06-r10)

## Execution Checklist
1. **Calibrate Fragments**: 
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet`
   - Use `stitch_sheets` to create `assembled_plan`

2. **Build Wall Foundations**: 
   - Run `build_wall_footprints` to generate `wall_footprints`
   - Execute `extrude_walls` to create `wall_solids`

3. **Resolve Door Positions**: 
   - [reuse skill: validate-door-prerequisites | confirms `wall_solids` and `assembled_plan` availability]
   - Execute `resolve_door_positions` to produce `door_positions`

4. **Create Walls with Openings**: 
   - Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`

5. **Define Room Boundaries**: 
   - Execute `trace_rooms` using `walls_with_openings` to create `room_boundaries`

6. **Construct Floor Slabs**: 
   - Run `build_floor_slabs` to produce `floor_slabs`

7. **Final Validation**: 
   - Inspect inventory to confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` are present
   - Use `inspect` to verify remaining resources and operations

8. **Publish Model**: 
   - Execute `publish` only when all required outputs are confirmed in inventory

## Cautions
- Cannot omit `build_floor_slabs` as it's required for complete_model (dependency-fp06-r03)
- Must resolve door positions before cutting openings (sequential-wall-prep-with-door-validation)
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `stitch_sheets`) are required for assembled_plan
- All operations must follow prerequisite order to avoid irreversible failures
- Final publication requires explicit confirmation of all artifacts in inventory

Current observations and environment feedback always override this skill.