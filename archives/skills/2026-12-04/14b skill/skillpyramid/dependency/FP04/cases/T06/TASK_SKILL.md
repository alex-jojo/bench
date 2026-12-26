# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing calibrated plan data, avoiding unnecessary wall network construction

## Possible Strategies
Direct resolution using pre-calibrated plan data (assembled_plan, metric_mosaic) when available, following the sequence: inspect → resolve_door_positions → publish

## Retrieved Lessons
- building-complete-model-workflow: Sequential phase approach shows resolve_door_positions requires wall network data but this workflow avoids redundant steps when calibration data is pre-present
- dependency-fp04-r01: Confirms resolve_door_positions depends on calibrated plan and wall axes data
- dependency-fp04-r06: Highlights resolve_door_positions must be executed explicitly even when wall network construction is complete

## Execution Checklist
1. Inspect to confirm assembled_plan and metric_mosaic are in available_outputs
2. Execute resolve_door_positions to generate door_positions output
3. Verify door_positions is present in confirmed inventory
4. Use publish tool when all required outputs are complete

## Cautions
- Avoid unnecessary wall network construction if resolve_door_positions can use existing calibration data
- Verify resolve_door_positions doesn't require unlisted prerequisites (e.g., wall_solids or room_boundaries)
- Ensure metric_mosaic is properly calibrated before execution (assembled_plan must be present)

Current observations and environment feedback always override this skill.