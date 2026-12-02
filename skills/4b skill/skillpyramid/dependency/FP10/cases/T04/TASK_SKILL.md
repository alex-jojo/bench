# Prepare Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate full-height wall solids and cut scheduled openings to deliver the required output `walls_with_openings`.

## Possible Strategies
1. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `resolve_door_positions`.
2. **Extrude Walls**: Generate full-height wall solids from the `wall_network` using `extrude_walls`.
3. **Cut Openings**: Modify wall solids using resolved door positions to produce `walls_with_openings`.

## Retrieved Lessons
- **resolve_door_positions**: Essential for defining openings in model coordinates (dependency-fp10-r01).
- **extrude_walls**: Requires `wall_network` to generate `wall_solids` (dependency-fp10-r12).
- **cut_openings**: Requires `wall_solids` and scheduled openings (from `resolve_door_positions`) to produce `walls_with_openings` (dependency-fp10-r12).

## Execution Checklist
1. **Resolve Door Positions**: 
   - Use `resolve_door_positions` to generate `door_positions` if not already present in the inventory.
   - Verify `door_positions` are in the confirmed inventory before proceeding.
2. **Extrude Walls**: 
   - Apply `extrude_walls` to `wall_network` to produce `wall_solids`.
   - Ensure `wall_network` is available in the starting stock.
3. **Cut Openings**: 
   - Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.
   - Confirm `walls_with_openings` is in the confirmed inventory before submitting.

## Cautions
- **Single-Use Processing**: Do not repeat operations that have already been completed (e.g., `extrude_walls` after `cut_openings`).
- **Resource Constraints**: Monitor work units and remaining calls to avoid exceeding limits.
- **Inventory Dependencies**: Ensure all required inputs (e.g., `wall_network`, `door_positions`) are available before proceeding.
- **Order Sensitivity**: `cut_openings` must follow `extrude_walls` to ensure `wall_solids` are available.

Current observations and environment feedback always override this skill.