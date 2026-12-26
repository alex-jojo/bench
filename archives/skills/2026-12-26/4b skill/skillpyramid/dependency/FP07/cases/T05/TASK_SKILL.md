# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the deliverable `walls_with_openings` by cutting scheduled openings in full-height wall solids, leveraging existing axis and split data.

## Possible Strategies
1. Use `extrude_walls` to generate wall_solids from available `wall_axes`.
2. Resolve door positions using `resolve_door_positions` with `split_axes` and `wall_axes`.
3. Cut openings in wall_solids using `cut_openings` with door positions.
4. Confirm all outputs and publish.

## Retrieved Lessons
- Use `extrude_walls` to generate wall_solids from `wall_axes` (available in starting stock).
- Use `resolve_door_positions` to locate openings, requiring `split_axes` (available) and `wall_axes`.
- `cut_openings` requires both `wall_solids` and `door_positions` for valid processing.

## Execution Checklist
1. **Check for wall_solids**: If not available, call `extrude_walls` using `wall_axes` (from starting stock).
2. **Check for door_positions**: If not available, call `resolve_door_positions` with `split_axes` (from starting stock) and `wall_axes`.
3. **Cut openings**: Call `cut_openings` with confirmed `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in available_outputs.

## Cautions
- Ensure `wall_solids` and `door_positions` are available before calling `cut_openings`.
- Verify work units (12) are sufficient for `extrude_walls` (1) and `cut_openings` (1).
- Do not reprocess already produced outputs (e.g., `walls_with_openings`).
- If `split_axes` are unavailable, skip `resolve_door_positions` and assume no openings.

Current observations and environment feedback always override this skill.