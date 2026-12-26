# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model assembly for floor-plan deliverables requiring interconnected walls, scheduled door openings, and room-specific floor slabs, built on preprocessed components.

## Possible Strategies
Follow canonical workflow: extrude walls → resolve door positions → cut openings → build floor slabs → publish, leveraging preexisting wall footprints and room boundaries.

## Retrieved Lessons
- **floor-plan-model-assembly-composition**: Sequential execution of wall extrusion, door positioning, room boundary identification, and floor slab generation
- **dependency-fp06-r14**: Metric calibration dependencies and wall network initialization
- **dependency-fp06-r16**: Verified sequence for complete_model delivery (extrude → resolve → cut → trace → build → publish)

## Execution Checklist
1. **Inventory Check**: Confirm `wall_footprints` and `room_boundaries` are present (already in starting_stock)
2. **Wall Extrusion**: If `wall_solids` not in inventory, execute `extrude_walls` (requires `wall_footprints`)
3. **Door Positioning**: Use `resolve_door_positions` to align openings with `wall_solids`
4. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings`
5. **Floor Slabs**: Execute `build_floor_slabs` (requires `room_boundaries`)
6. **Final Verification**: Confirm both `floor_slabs` and `walls_with_openings` are in inventory
7. **Publication**: Use `publish` tool only when all required artifacts are confirmed

## Cautions
- Avoid reprocessing completed operations (single-use processing rule)
- Ensure `resolve_door_positions` precedes `cut_openings` for coordinate alignment
- Verify work_units (12 available) before initiating processing steps
- Only use `publish` when both `floor_slabs` and `walls_with_openings` are confirmed
- Starting_stock already contains `assembled_plan` and `metric_mosaic` - no need to recalibrate

Current observations and environment feedback always override this skill.