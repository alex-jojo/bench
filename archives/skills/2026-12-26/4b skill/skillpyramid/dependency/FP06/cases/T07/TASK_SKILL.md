# Walls with Openings Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially creating wall solids and cutting scheduled openings, ensuring all prerequisite outputs are available.

## Possible Strategies
1. **Prepare Wall Network**: Use `split_intersections` and `weld_endpoints` to form a coherent wall network if not already present.
2. **Build Wall Footprints**: Apply `build_wall_footprints` to create wall footprints.
3. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids.
4. **Resolve Door Positions**: Call `resolve_door_positions` to locate openings in model coordinates.
5. **Cut Openings**: Execute `cut_openings` to finalize walls_with_openings.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` to ensure coherence.
- **Resource Management**: Monitor work units and calls to avoid exceeding limits.
- **Prerequisite Checks**: Verify availability of `wall_solids` and `door_positions` before cutting openings.

## Execution Checklist
1. **Check Wall Network**: If `wall_network` or `split_axes` are not in available_outputs, run `split_intersections` → `weld_endpoints`.
2. **Build Wall Footprints**: Use `build_wall_footprints` if not already present.
3. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids`.
4. **Resolve Door Positions**: Call `resolve_door_positions` to obtain `door_positions`.
5. **Cut Openings**: Run `cut_openings` to produce `walls_with_openings`.
6. **Confirm Output**: Ensure `walls_with_openings` is in available_outputs before publishing.

## Cautions
- **Irreversible Steps**: Once a tool is applied, it cannot be repeated. Reusing completed operations voids the candidate.
- **Resource Constraints**: Track work units and remaining calls to avoid exceeding limits.
- **Prerequisite Dependency**: `cut_openings` requires `wall_solids` and `door_positions`; missing inputs prevent finalization.
- **Publication Requirement**: Use `publish` only when all artifacts (including `walls_with_openings`) are confirmed in available_outputs.

Current observations and environment feedback always override this skill.