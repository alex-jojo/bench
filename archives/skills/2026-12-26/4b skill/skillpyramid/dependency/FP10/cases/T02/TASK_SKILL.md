# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using wall axes, split axes, and wall network data from the starting inventory.

## Possible Strategies
1. Verify availability of wall_axes, split_axes, and wall_network from starting_stock
2. Apply resolve_door_positions to generate door_positions
3. Confirm door_positions is in confirmed inventory before publishing

## Retrieved Lessons
- sequential-floor-plan-construction: Use axis-based positioning for door placement
- dependency-fp10-r14: Required outputs (door_positions) must be confirmed in inventory
- dependency-fp10-r19: Axis data (split_axes, wall_axes) is sufficient for door resolution

## Execution Checklist
1. [Inspect] Confirm wall_axes, split_axes, and wall_network are available in inventory
2. [Resolve Door Positions] Call `resolve_door_positions` to generate door_positions
3. [Verify] Ensure door_positions is in confirmed inventory
4. [Publish] Call `publish` when all requirements are met

## Cautions
- Do not repeat resolve_door_positions after it has been completed
- Ensure no calibration steps are needed as metric_mosaic is already available
- Single-use processing prevents reusing completed operations
- Missing intermediate outputs (e.g., wall_network) void the candidate
- Always verify inventory completeness before publishing

Current observations and environment feedback always override this skill.