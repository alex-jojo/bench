# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from wall_axes and cutting scheduled openings, leveraging existing starting outputs and required tools.

## Possible Strategies
1. **Resolve Door Positions**: Locate scheduled openings in model coordinates to define where cuts will occur.
2. **Extrude Walls**: Generate full-height wall solids from available wall_axes.
3. **Cut Openings**: Apply scheduled openings to the wall solids to produce the final output.

## Retrieved Lessons
- **extrude_walls** (generates wall_solids) and **cut_openings** (requires wall_solids) are critical for the workflow.
- **resolve_door_positions** (produces door_positions) is necessary to define the openings for cutting.
- **split_intersections** and **weld_endpoints** may be preprocessed, as split_axes are already in starting stock.

## Execution Checklist
1. **Check Inputs**: Ensure wall_axes are available (present in starting stock).
2. **Resolve Door Positions**: Run `resolve_door_positions` to generate door_positions.
3. **Extrude Walls**: Use `extrude_walls` on wall_axes to create wall_solids.
4. **Cut Openings**: Apply `cut_openings` to wall_solids using door_positions.
5. **Publish**: Confirm walls_with_openings is in inventory and call `publish`.

## Cautions
- Ensure wall_solids are generated before cutting openings to avoid errors.
- Avoid redundant processing of already completed steps (e.g., split_intersections, weld_endpoints are preprocessed).
- Verify all required outputs (walls_with_openings) are confirmed before publishing.