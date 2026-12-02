# Prepare Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
This skill is designed to prepare walls with scheduled openings by generating full-height walls and cutting the openings, ensuring the required output is produced efficiently.

## Possible Strategies
- Use `extrude_walls` with available `wall_axes` to generate `wall_solids`.
- Apply `cut_openings` to `wall_solids` using scheduled openings from `door_positions`.
- Ensure all required inputs (e.g., `wall_axes`, `door_positions`) are present in the inventory before proceeding.

## Retrieved Lessons
- **extrude_walls**: Generate full-height wall solids from wall axes (e.g., `wall_axes` in starting stock).
- **cut_openings**: Modify wall solids using scheduled openings (e.g., `door_positions` from prior steps).
- **Order matters**: `wall_solids` must be generated before `cut_openings` to avoid voiding the candidate.
- **Resource constraints**: Monitor work units and remaining calls to avoid exceeding limits.

## Execution Checklist
1. **Check inventory**: Confirm `wall_axes` and `door_positions` are available.
2. **Extrude walls**: Run `extrude_walls` to produce `wall_solids` from `wall_axes`.
3. **Validate wall_solids**: Ensure `wall_solids` is in the inventory before proceeding.
4. **Cut openings**: Execute `cut_openings` on `wall_solids` to generate `walls_with_openings`.
5. **Verify output**: Confirm `walls_with_openings` is confirmed in the inventory.
6. **Submit if complete**: Use `publish` only when all artifacts (e.g., `walls_with_openings`, `door_positions`) are confirmed.

## Cautions
- **Order dependency**: Skipping `extrude_walls` before `cut_openings` will void the candidate.
- **Resource limits**: Ensure sufficient work units (≥1) and calls (≥1) are available.
- **Input availability**: Missing `door_positions` or `wall_axes` will prevent successful execution.
- **Single-use processing**: Do not repeat `extrude_walls` or `cut_openings` after they’ve been used.
- **Alternative workflows**: If `split_axes` or `wall_network` are present, they may reduce the need for `extrude_walls`, but this requires validation.

Current observations and environment feedback always override this skill.