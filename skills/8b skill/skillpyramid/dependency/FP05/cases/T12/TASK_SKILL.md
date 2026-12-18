# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with walls, openings, rooms, and floor slabs using calibrated drawing fragments and spatial relationships.

## Possible Strategies
1. Calibrate assembled fragments to create metric alignment
2. Extrude wall footprints to create full-height wall solids
3. Cut openings in walls using resolved door positions
4. Build floor slabs based on room boundaries
5. Validate all required outputs before final publication

## Retrieved Lessons
- **Wall Network Dependency**: Door positioning requires wall network formation (dependency-fp05-r01)
- **Extrusion Priority**: Wall solids must be created before openings (dependency-fp05-r19)
- **Sequential Processing**: Wall footprints → extrusion → openings → floor slabs (dependency-fp05-r09)
- **Calibration Requirement**: Assembled plan must be metrically aligned (floor-plan-model-assembly)

## Execution Checklist
- **Verify Inventory**: Confirm `assembled_plan`, `wall_network`, `door_positions`, `room_boundaries`, and `wall_footprints` are present
- **Calibrate Mosaic**: Use `calibrate_mosaic` with `assembled_plan` to create `metric_mosaic` (1 work unit)
- **Extrude Walls**: Execute `extrude_walls` with `wall_footprints` to generate `wall_solids` (1 work unit)
- **Cut Openings**: Run `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings` (1 work unit)
- **Build Floors**: Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs` (1 work unit)
- **Final Inspection**: Check for `walls_with_openings`, `floor_slabs`, and `metric_mosaic` before publishing
- **Submit Model**: Use `publish` when all required outputs are confirmed (0 work units)

## Cautions
- Do not repeat steps - redundant processing voids the candidate
- Ensure `wall_solids` are created before `cut_openings`
- Validate all outputs are present before submission
- Calibrate fragments before metric alignment operations
- Avoid processing missing inputs (e.g., missing `wall_solids` will block openings)
- Monitor remaining calls (14 available) and work units (12 available)

Current observations and environment feedback always override this skill.