# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate model-coordinate door positions by reusing pre-processed wall network and split axes data from the supplied drawing.

## Possible Strategies
Leverage the pre-existing wall_network and split_axes artifacts in starting_stock to directly execute resolve_door_positions, avoiding redundant calibration or pipeline steps already completed.

## Retrieved Lessons
- dependency-fp07-r11: Confirms resolve_door_positions requires validated room_boundaries, which are implicitly confirmed through the presence of wall_network and split_axes in starting_stock
- wall-network-and-room-boundary-processing-pipeline: Validates that split_axes and wall_network are sufficient prerequisites for door positioning without needing to re-execute pipeline steps

## Execution Checklist
1. Confirm wall_network and split_axes are present in starting_stock (already available per initial observation)
2. Execute resolve_door_positions to generate door_positions (required_output)
3. Verify door_positions appears in available_outputs
4. Use publish to submit the deliverable when all required artifacts are confirmed

## Cautions
- Do not re-execute split_intersections or weld_endpoints as they are already accounted for in starting_stock
- Ensure resolve_door_positions is called before any wall modification operations (not applicable here)
- Verify door_positions is explicitly present in inventory before submission

Current observations and environment feedback always override this skill.