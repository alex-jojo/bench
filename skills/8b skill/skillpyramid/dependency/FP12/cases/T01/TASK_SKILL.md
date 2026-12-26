# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, walls, and scheduled door openings by executing required processing steps in the correct order.

## Possible Strategies
1. Construct floor slabs from source_sheets using `build_floor_slabs`
2. Extrude wall footprints into solid walls with `extrude_walls`
3. Resolve door positions in model coordinates using `resolve_door_positions`
4. Cut openings in walls using `cut_openings` with resolved door positions
5. Calibrate the assembled plan for metric consistency with `calibrate_mosaic`

## Retrieved Lessons
- **Floor Slabs Requirement**: `build_floor_slabs` must precede `publish` (dependency-fp12-r04)
- **Wall Construction Sequence**: `build_wall_footprints` → `extrude_walls` → `cut_openings` (dependency-fp12-r20)
- **Door Position Dependency**: `resolve_door_positions` must precede `cut_openings` (dependency-fp12-r02)
- **Opening Creation**: `walls_with_openings` requires both `wall_solids` and `door_positions` (dependency-fp12-r09)

## Execution Checklist
- Confirm `source_sheets` is in starting_stock
- Execute `build_floor_slabs` to create floor_slabs
- Run `build_wall_footprints` to generate wall_footprints
- Use `extrude_walls` to produce wall_solids from wall_footprints
- Call `resolve_door_positions` to obtain door_positions
- Apply `cut_openings` with door_positions and wall_solids to create walls_with_openings
- Calibrate assembled plan with `calibrate_mosaic` using source_sheets
- Verify all required outputs (floor_slabs, wall_solids, walls_with_openings, metric_mosaic) are present
- Use `publish` when all artifacts are confirmed in inventory

## Cautions
- Do not omit `extrude_walls` before `cut_openings` (wall_solids required)
- Ensure `resolve_door_positions` completes before cutting openings
- Verify all required outputs are present before submission
- Avoid repeating completed processing operations
- The sequence must include: floor slabs → wall extrusion → door positioning → opening cuts → plan calibration

Current observations and environment feedback always override this skill.