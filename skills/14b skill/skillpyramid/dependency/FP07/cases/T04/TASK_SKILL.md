# Wall Model Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly workflow to deliver walls_with_openings by extruding walls from network data, resolving door positions, and cutting openings in sequence.

## Possible Strategies
1. Use wall_network from starting_stock to generate wall_solids via extrude_walls
2. Resolve door positions in model coordinates using resolve_door_positions
3. Cut openings in wall_solids using cut_openings
4. Verify deliverable completeness before publishing

## Retrieved Lessons
- **model-assembly-coordination**: Inventory verification confirms wall_network and assembled_plan are pre-processed. Interdependent components require sequential processing.
- **dependency-fp07-r06**: Wall model construction sequence confirms extrude_walls depends on wall_network, and resolve_door_positions must precede cut_openings.
- **model-assembly-workflow**: Coordinated assembly confirms extrusion, position resolution, and cutting must follow strict dependency order.

## Execution Checklist
1. Confirm wall_solids availability:
   - If missing, execute `extrude_walls` using wall_network from starting_stock
2. Confirm door_positions availability:
   - If missing, execute `resolve_door_positions` using wall_network and assembled_plan
3. Execute `cut_openings` with wall_solids and door_positions to produce walls_with_openings
4. Verify walls_with_openings is in available_outputs
5. Use `publish` only when all required deliverables are confirmed in inventory

## Cautions
- Avoid repeating completed operations that produce listed outputs (e.g., wall_solids, door_positions)
- Ensure wall_solids are generated before cutting operations
- Verify door_positions are resolved before cutting
- Monitor remaining_calls (14) and work_units (12) to avoid exhaustion
- Do not bypass required intermediate steps like extrude_walls or resolve_door_positions

Current observations and environment feedback always override this skill.