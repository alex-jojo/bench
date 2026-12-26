# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Wall model assembly to deliver `walls_with_openings` by cutting scheduled openings in wall solids.

## Possible Strategies
1. Generate wall network using existing axes data
2. Create wall footprints from assembled plan
3. Extrude walls to create solid geometry
4. Resolve door positions in model coordinates
5. Cut openings in wall solids

## Retrieved Lessons
- From *dependency-fp04-r20*: The sequence `extrude_walls → resolve_door_positions → cut_openings` is required to produce `walls_with_openings`.
- From *dependency-fp04-r05*: If `wall_solids` are pre-existing, `resolve_door_positions → cut_openings` suffices.
- From *complete-model-assembly-workflow*: Wall network generation (via `weld_endpoints`) is a prerequisite for wall footprint creation.

## Execution Checklist
1. **Check wall network**: If `wall_network` is not in available_outputs, run `weld_endpoints` using `wall_axes` and `split_axes` to create it.
2. **Build wall footprints**: Execute `build_wall_footprints` using `assembled_plan` and `wall_network` to produce `wall_footprints`.
3. **Extrude walls**: Run `extrude_walls` to generate `wall_solids` from `wall_footprints`.
4. **Resolve door positions**: Execute `resolve_door_positions` to locate openings in model coordinates.
5. **Cut openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
6. **Verify inventory**: Confirm `walls_with_openings` is present before calling `publish`.

## Cautions
- Avoid repeating operations already in starting_stock (e.g., `assembled_plan` and `metric_mosaic` are already available).
- Ensure `wall_solids` and `door_positions` are generated before `cut_openings`.
- Verify all required inputs exist before executing any operation (e.g., `wall_network` must be created if missing).
- Do not attempt to reuse `build_wall_footprints` if `wall_network` is not properly generated.

Current observations and environment feedback always override this skill.