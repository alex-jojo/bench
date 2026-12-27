# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the walls with all scheduled openings cut, ensuring the required output `walls_with_openings` is confirmed in the inventory.

## Possible Strategies
1. **Extrude walls** to generate full-height wall solids from the available wall network.
2. **Trace rooms** to identify enclosed spaces and derive room boundaries.
3. **Resolve door positions** using room boundaries to locate scheduled openings.
4. **Cut openings** in the wall solids using the resolved door positions to produce the final output.

## Retrieved Lessons
- **`construct-floor-plan-model`**: Emphasizes sequential integration of structural and spatial components.
- **`sequential-integration-of-structural-and-spatial-components`**: Highlights the need for ordered processing of wall and room elements.
- **`dependency-fp08-r14`**: Confirms the dependency chain `trace_rooms → resolve_door_positions → cut_openings` for `walls_with_openings`.
- **`dependency-fp08-r20`**: Validates the sequence `build_floor_slabs → extrude_walls → resolve_door_positions → cut_openings → publish`.

## Execution Checklist
1. **Confirm availability**: Ensure `wall_network` is in the inventory (from starting stock).
2. **Extrude walls**: Run `extrude_walls` to generate `wall_solids` (requires `wall_network`).
3. **Trace rooms**: Execute `trace_rooms` to produce `room_boundaries` (required for `resolve_door_positions`).
4. **Resolve door positions**: Use `resolve_door_positions` with `room_boundaries` to generate `door_positions`.
5. **Cut openings**: Apply `cut_openings` to `wall_solids` and `door_positions` to produce `walls_with_openings`.
6. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- **Prerequisite checks**: Ensure `wall_solids` and `door_positions` are available before `cut_openings`.
- **Resource limits**: Monitor work units (start with 12) and remaining calls (start with 14) to avoid exceeding limits.
- **Single-use processing**: Do not repeat steps like `extrude_walls` or `cut_openings` once completed.
- **Inventory validation**: Verify all required outputs (`wall_solids`, `door_positions`, `walls_with_openings`) are confirmed before publishing.

Current observations and environment feedback always override this skill.