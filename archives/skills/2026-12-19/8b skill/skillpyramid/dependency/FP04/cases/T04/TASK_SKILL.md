# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall_network into solids, resolving door positions using wall_axes, and cutting openings from wall_solids.

## Possible Strategies
1. Extrude wall_network into wall_solids using extrude_walls
2. Resolve door positions from wall_axes and assembled_plan using resolve_door_positions
3. Cut openings from wall_solids using resolved door positions with cut_openings
4. Validate final output and resources before publishing

## Retrieved Lessons
- Use extrude_walls → resolve_door_positions → cut_openings sequence (from resolve-door-positions-cut-openings-workflow)
- Verify wall_network availability for extrusion
- Confirm wall_axes exists for door positioning
- Monitor work_units and remaining_calls throughout execution

## Execution Checklist
- [ ] Confirm wall_network is in available_outputs (starting_stock includes wall_network)
- [ ] Execute extrude_walls to produce wall_solids
- [ ] Verify wall_solids is in available_outputs
- [ ] Use resolve_door_positions with wall_solids and assembled_plan (starting_stock includes assembled_plan)
- [ ] Confirm door_positions is in available_outputs
- [ ] Apply cut_openings to wall_solids using door_positions
- [ ] Inspect available_outputs to confirm walls_with_openings is present
- [ ] Check remaining_work_units > 0 and remaining_calls > 0 before publishing

## Cautions
- Do not proceed without wall_network or wall_axes
- Cannot repeat extrude_walls after wall_solids is produced
- Missing door_positions voids the candidate
- Ensure sufficient work_units (current: 12) for all operations
- Submission requires all artifacts in inventory and valid resources

Current observations and environment feedback always override this skill.