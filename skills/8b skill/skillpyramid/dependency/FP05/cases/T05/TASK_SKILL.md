# Wall Openings Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by resolving door positions, extruding walls, and cutting openings in the correct sequence.

## Possible Strategies
1. Verify starting stock includes: assembled_plan, east_metric, west_metric, split_axes, wall_axes
2. Extrude walls to create full-height wall solids (requires build_wall_footprints → extrude_walls)
3. Resolve door positions using scheduled openings
4. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **dependency-fp05-r20**: Requires build_wall_footprints → extrude_walls → cut_openings sequence
- **sequential-model-assembly-schema**: Wall network formation (split_axes → weld_endpoints) is prerequisite
- **dependency-fp05-r06**: Door positions must be resolved before cutting openings

## Execution Checklist
- [ ] Confirm starting_stock contains: assembled_plan, east_metric, west_metric, split_axes, wall_axes
- [ ] Execute `extrude_walls` if wall_solids not available (requires build_wall_footprints)
- [ ] Run `resolve_door_positions` to determine opening locations
- [ ] Perform `cut_openings` using door_positions and wall_solids
- [ ] Verify walls_with_openings is in confirmed inventory
- [ ] Use `publish` when all required outputs are available

## Cautions
- Starting stock lacks direct wall solids; full extrusion required
- Coordinate calibration (east/west metrics) must precede opening resolution
- Work unit constraints: 12 units available for extrusion and cutting operations
- Do not skip door position resolution - it's prerequisite for cutting openings

Current observations and environment feedback always override this skill.