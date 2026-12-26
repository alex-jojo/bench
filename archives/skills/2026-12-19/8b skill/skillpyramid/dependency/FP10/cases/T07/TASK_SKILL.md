# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding wall footprints into full-height solids and cutting openings based on resolved door positions.

## Possible Strategies
1. Ensure wall footprints are established from the supplied `assembled_plan`
2. Resolve door positions from scheduled openings
3. Extrude walls to create full-height solids
4. Cut openings using resolved door positions

## Retrieved Lessons
- **Mandatory Order**: `extrude_walls` must precede `cut_openings` (from `extrude-walls-before-cut-openings`)
- **Dependency Chain**: `resolve_door_positions` is required for accurate opening placement (from `extrude-and-cut`)
- **Wall Footprints Requirement**: `build_wall_footprints` is needed if footprints aren't already available (from `dependency-fp10-r05`)
- **No Redundancy**: Avoid unnecessary steps like `split_intersections` or `weld_endpoints`

## Execution Checklist
- **Check Inventory**: Confirm `assembled_plan` and `source_sheets` are available from starting stock
- **Build Wall Footprints**: If `wall_footprints` missing, execute `build_wall_footprints`
- **Resolve Door Positions**: Execute `resolve_door_positions` to locate openings in model coordinates
- **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` from `wall_footprints`
- **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
- **Verify Output**: Confirm `walls_with_openings` appears in `available_outputs` before submission

## Cautions
- **Single-Use Constraint**: Repeating any processing step voids the candidate
- **Prerequisite Check**: Cannot proceed without valid `wall_solids` or `door_positions`
- **Work Unit Limit**: Monitor remaining work units (12 available)
- **Submission Only**: Use `publish` when all artifacts are validated in `available_outputs`

Current observations and environment feedback always override this skill.