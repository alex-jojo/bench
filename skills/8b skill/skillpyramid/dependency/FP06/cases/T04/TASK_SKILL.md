# Create Walls with Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall network into solids, resolving door positions, and cutting openings according to architectural plan

## Possible Strategies
1. Extrude wall_network to create wall_solids (required for openings)
2. Resolve door positions using metric_mosaic and wall_axes
3. Cut openings in wall_solids using resolved door positions
4. Validate completion before submission

## Retrieved Lessons
- **complete-model-sequence**: Requires extrusion before openings (extrude_walls → cut_openings)
- **dependency-fp06-r04**: Missing wall_solids prevents successful openings (extrude_walls is mandatory)
- **dependency-fp06-r12**: Wall_network is prerequisite for floor slabs (validated as available in starting_stock)

## Execution Checklist
1. **Inspect initial inventory** to confirm wall_network is available
2. **Extrude walls** using `extrude_walls` (consumes 1 work unit)
   - Requires wall_network from starting_stock
   - Produces wall_solids (critical prerequisite for openings)
3. **Resolve door positions** using `resolve_door_positions` (consumes 1 work unit)
   - Uses metric_mosaic and wall_axes from starting_stock
   - Produces door_positions (required for openings)
4. **Cut openings** using `cut_openings` (consumes 1 work unit)
   - Requires wall_solids and door_positions from prior steps
   - Produces final walls_with_openings
5. **Final inspection** to confirm walls_with_openings in inventory
6. **Publish** using `publish` tool when all required outputs are available

## Cautions
- Cannot skip extrusion step (wall_solids required for openings)
- Door positions must be resolved before cutting openings
- Verify all outputs exist before submission
- Work units: 3 steps × 1 unit = 3 units (leaves 9 units remaining)
- Remaining calls: 14 calls available for validation and submission

Current observations and environment feedback always override this skill.