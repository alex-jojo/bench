# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding wall networks into solids, resolving door positions using calibration data, and cutting openings in wall solids.

## Possible Strategies
1. Extrude wall_network into wall_solids using `extrude_walls`
2. Resolve door positions using `resolve_door_positions` with split_axes and metric_mosaic
3. Cut openings in wall_solids using `cut_openings` with resolved door positions
4. Verify all required outputs before submission

## Retrieved Lessons
- **Extrusion Dependency**: `extrude_walls` must precede `cut_openings` (dependency-fp12-r09)
- **Position Resolution**: Requires split_axes and metric_mosaic for accurate door positioning (dependency-fp12-r18)
- **Single-Use Constraints**: All operations are single-use; cannot repeat completed steps (dependency-fp12-r11)

## Execution Checklist
1. **Verify Prerequisites**: Confirm wall_network, split_axes, and metric_mosaic are in available_outputs
2. **Extrude Walls**: Execute `extrude_walls` to generate wall_solids from wall_network
3. **Resolve Door Positions**: Run `resolve_door_positions` using split_axes and metric_mosaic to get door_positions
4. **Cut Openings**: Apply `cut_openings` to wall_solids with door_positions to produce walls_with_openings
5. **Inspect Inventory**: Use `inspect` to confirm walls_with_openings is in available_outputs
6. **Submit Work**: Execute `publish` when all required outputs are confirmed

## Cautions
- Requires wall_network as input; depends on split_axes and metric_mosaic for calibration
- Must execute `resolve_door_positions` before `cut_openings` to ensure accurate openings
- Single-use operations: Cannot repeat completed steps without voiding the workflow
- Verify all required outputs (walls_with_openings) before submission

Current observations and environment feedback always override this skill.