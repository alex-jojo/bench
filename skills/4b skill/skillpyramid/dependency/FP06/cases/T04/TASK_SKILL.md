# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls to produce `walls_with_openings` using existing structural data and required tools.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` on `wall_network` to generate `wall_solids`.
2. **Resolve Door Positions**: Apply `resolve_door_positions` to map openings to model coordinates.
3. **Cut Openings**: Execute `cut_openings` on `wall_solids` with `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **Extrude Walls**: `extrude_walls` is required to generate `wall_solids` from `wall_network` (dependency-fp06-r11).
- **Resolve Door Positions**: `resolve_door_positions` is necessary to locate openings in model coordinates (dependency-fp06-r09).
- **Cut Openings**: `cut_openings` directly produces `walls_with_openings` when preceded by preparatory steps (dependency-fp06-r11).

## Execution Checklist
- **Confirm `wall_network` is available** (present in starting stock).
- **Execute `extrude_walls`** to generate `wall_solids`.
- **Run `resolve_door_positions`** to obtain `door_positions`.
- **Apply `cut_openings`** to `wall_solids` and `door_positions` to produce `walls_with_openings`.
- **Verify `walls_with_openings` is in confirmed inventory** before calling `publish`.

## Cautions
- **Do not reuse completed processing**: Repeating steps voids the candidate and ends the order.
- **Ensure `wall_network` is available** before extrusion; missing it invalidates the workflow.
- **Check resource limits**: Work units consumed by `extrude_walls`, `resolve_door_positions`, and `cut_openings` must not exceed available capacity.
- **Avoid missing intermediate steps**: `resolve_door_positions` is critical for aligning openings with wall structures.

Current observations and environment feedback always override this skill.