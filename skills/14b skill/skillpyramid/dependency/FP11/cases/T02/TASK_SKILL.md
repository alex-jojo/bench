# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for a floor-plan model with pre-assembled plan data and wall axes

## Possible Strategies
Leverage pre-processed wall axes and network data to resolve door positions through direct coordinate mapping, following dependencies established in prior plan assembly workflows

## Retrieved Lessons
- floor-plan-model-assembly-workflow: Confirms wall_axes and wall_network are prerequisites for door position resolution
- dependency-fp11-r06: Demonstrates that resolve_door_positions must be executed after wall axes extraction or plan assembly
- dependency-fp11-r16: Shows that door position resolution is a critical step before cut_openings in wall model workflows

## Execution Checklist
1. Confirm availability of wall_axes in starting_stock (already present)
2. Execute resolve_door_positions to generate door_positions artifact
3. Verify door_positions appears in available_outputs inventory
4. Use publish tool to submit deliverable when all required outputs are confirmed

## Cautions
- Do not reprocess wall_axes or wall_network as they are already in starting_stock
- Avoid redundant calibration steps since east_metric/west_metric are already present
- Ensure resolve_door_positions is executed before any publication attempt
- Publication fails if door_positions is not confirmed in inventory

Current observations and environment feedback always override this skill.