# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors and walls, including scheduled door openings, using available spatial data and drawing fragments.

## Possible Strategies
1. Verify starting_stock contains required inputs: `assembled_plan`, `door_positions`, `room_boundaries`, `wall_network`, `wall_footprints`
2. Generate missing wall solids through extrusion
3. Cut door openings using resolved positions
4. Create floor slabs using room boundaries
5. Calibrate assembled plan for metric alignment
6. Publish final deliverable when all components are available

## Retrieved Lessons
- **Wall Extrusion First** (dependency-fp07-r09): `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings
- **Floor Slab Requirements** (dependency-fp07-r13): `build_floor_slabs` needs `room_boundaries` and `wall_footprints` (both present in starting_stock)
- **Door Position Dependency** (dependency-fp07-r03): `resolve_door_positions` requires `wall_network` and `room_boundaries` (both available)
- **Sequential Processing** (dependency-fp07-r10): Critical to maintain order between wall extrusion, opening cuts, and floor slab creation

## Execution Checklist
- **Check Inventory**: Confirm `wall_solids` and `floor_slabs` are missing (they are not in starting_stock)
- **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` (required for `cut_openings`)
- **Cut Openings**: Apply `cut_openings` with existing `door_positions` to produce `walls_with_openings`
- **Build Floors**: Execute `build_floor_slabs` using available `room_boundaries` and `wall_footprints`
- **Verify Completeness**: Ensure `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory
- **Submit Model**: Use `publish` when all required outputs are confirmed

## Cautions
- Do not skip `extrude_walls` before `cut_openings` (will fail publication)
- Starting_stock lacks `wall_solids` and `floor_slabs` requiring explicit creation
- Maintain processing order to avoid missing dependencies
- Calibration steps (`calibrate_mosaic`, `stitch_sheets`) are already in starting_stock and not required for this deliverable
- Door positions depend on `wall_network` and `room_boundaries` which are available

Current observations and environment feedback always override this skill.