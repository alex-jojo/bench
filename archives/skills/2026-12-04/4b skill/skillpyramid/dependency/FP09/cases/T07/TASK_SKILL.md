# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver walls with all scheduled openings cut, producing the required output `walls_with_openings`.

## Possible Strategies
1. **Extract Wall Axes**: Begin by extracting wall axes from the source sheets to define the wall network.
2. **Split Intersections**: Split the axes at crossings and junctions to create a detailed wall network.
3. **Weld Endpoints**: Join coincident endpoints into a coherent wall network.
4. **Resolve Door Positions**: Locate each scheduled opening in model coordinates.
5. **Extrude Walls**: Generate full-height wall solids based on the wall network.
6. **Cut Openings**: Cut the scheduled openings in the wall solids to produce `walls_with_openings`.
7. **Publish**: Confirm all required outputs are in the inventory and submit the final deliverable.

## Retrieved Lessons
- **Architectural Model Construction**: Follow the sequence of fragment calibration, axis processing, wall modeling, and opening resolution to generate validated model outputs.
- **Wall Model Preparation**: Ensure `split_intersections`, `weld_endpoints`, and `resolve_door_positions` are executed before extruding walls and cutting openings.
- **Resource Management**: Use available resources efficiently, avoiding redundant operations that consume work units.

## Execution Checklist
1. **Check Available Outputs**: Confirm `wall_axes` and `split_axes` are available. If not, run `extract_wall_axes` and `split_intersections`.
2. **Weld Endpoints**: Run `weld_endpoints` to create a coherent wall network.
3. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings.
4. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`.
5. **Cut Openings**: Execute `cut_openings` to create `walls_with_openings`.
6. **Publish**: Use `publish` only when all required outputs (`walls_with_openings`) are confirmed in the inventory.

## Cautions
- **Single-Use Processing**: Do not repeat already completed operations. Each processing step is irreversible.
- **Resource Constraints**: Monitor work units and remaining calls to avoid exceeding limits.
- **Dependency Checks**: Ensure all required inputs (e.g., `wall_axes`, `wall_network`) are available before proceeding.
- **Environment Feedback**: Prioritize actions based on current inventory and resource availability, overriding any pre-defined sequences if necessary.

Current observations and environment feedback always override this skill.