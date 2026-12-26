# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Wall-assembly task to deliver walls_with_openings by extruding wall networks, resolving door positions, and cutting openings.

## Possible Strategies
Follow the verified sequence: extrude wall network into solids → resolve door positions using calibrated plan data → cut openings in wall solids.

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Confirms extrude_walls must precede cut_openings, and wall_network is prerequisite for extrusion.
- **dependency-fp08-r05**: Validates resolve_door_positions must occur before cut_openings to ensure accurate positioning.
- **dependency-fp08-r06**: Highlights extrude_walls is mandatory to generate wall_solids required for opening cuts.

## Execution Checklist
1. **Verify Prerequisites**: Confirm wall_network (from starting_stock) and metric_mosaic (from starting_stock) are available.
2. **Extrude Walls**: Use `extrude_walls` on wall_network to generate wall_solids (consumes 1 work unit).
3. **Resolve Door Positions**: Use `resolve_door_positions` with assembled_plan and metric_mosaic to produce door_positions (consumes 1 work unit).
4. **Cut Openings**: Use `cut_openings` with wall_solids and door_positions to produce walls_with_openings (consumes 1 work unit).
5. **Publish**: Only when walls_with_openings is confirmed in inventory, use `publish` to finalize delivery.

## Cautions
- Do not reprocess wall_network (already present in starting_stock).
- Ensure sufficient work_units (3 required for this sequence; 12 available).
- Door position resolution depends on accurate metric_mosaic calibration.
- Skipping extrude_walls or resolve_door_positions will permanently void the candidate.

Current observations and environment feedback always override this skill.