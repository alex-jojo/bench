# Door Position Modeling Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from fragmented drawing inputs using calibration and plan assembly

## Possible Strategies
1. Stitch fragmented sheets into a unified plan
2. Extract wall geometry axes
3. Resolve door positions relative to the assembled plan
4. Confirm deliverable and publish

## Retrieved Lessons
- From *floor-plan-model-assembly-workflow*: Assembled plans require stitching fragments before processing
- From *dependency-fp11-r06*: Door position resolution depends on wall-axis extraction or plan assembly
- From *dependency-fp11-r17*: Coordinate resolution requires sequential processing of wall geometry

## Execution Checklist
1. Confirm source_sheets in inventory (already present per starting_stock)
2. Execute `stitch_sheets` to create assembled_plan (required for coordinate alignment)
3. Execute `extract_wall_axes` to get wall_axes (enables spatial reference for door positions)
4. Execute `resolve_door_positions` (produces required door_positions output)
5. Verify door_positions in available_outputs
6. Use `publish` to submit deliverable when inventory is complete

## Cautions
- Avoid repeating completed operations (check episode_completed_operations via inspect if needed)
- Ensure coordinate system consistency between fragments and final output
- Door positions depend on complete wall network topology - verify all wall geometry is processed
- Publication fails if door_positions is missing from inventory

Current observations and environment feedback always override this skill.