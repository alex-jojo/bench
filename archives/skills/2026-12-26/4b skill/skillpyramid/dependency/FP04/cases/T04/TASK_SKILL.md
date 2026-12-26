# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform architectural model processing to cut scheduled openings in walls, leveraging sequential tool application and dependency management.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` on `wall_network` to create `wall_solids`.
2. **Resolve Door Positions**: Apply `resolve_door_positions` to locate openings in model coordinates.
3. **Cut Openings**: Execute `cut_openings` on `wall_solids` to produce `walls_with_openings`.
4. **Finalize Delivery**: Use `publish` only when all required artifacts are confirmed in `available_outputs`.

## Retrieved Lessons
- **Sequential Tool Application**: Follow the order of `extrude_walls` → `resolve_door_positions` → `cut_openings` to ensure dependencies are met.
- **Scheduled Openings Handling**: `cut_openings` requires both `wall_solids` and `door_positions`, which must be explicitly resolved.

## Execution Checklist
1. **Check Availability**: Confirm `wall_network` is present in `available_outputs` before proceeding.
2. **Generate Wall Solids**: Run `extrude_walls` to produce `wall_solids` (requires `wall_network`).
3. **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions`.
4. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions` to create `walls_with_openings`.
5. **Verify Completion**: Ensure `walls_with_openings` is in `available_outputs` before invoking `publish`.

## Cautions
- **Dependency Chain**: Do not skip `resolve_door_positions` before `cut_openings`; this voids the candidate.
- **Work Unit Check**: Confirm sufficient `work_units` are available for `cut_openings` (12 total, 1 remaining).
- **No Repeats**: Avoid re-running `extrude_walls` after `wall_solids` is already present.
- **Publication Threshold**: `publish` is only valid when `walls_with_openings` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.