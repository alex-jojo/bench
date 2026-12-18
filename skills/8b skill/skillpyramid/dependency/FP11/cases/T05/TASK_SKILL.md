# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls to produce `walls_with_openings`, requiring sequential processing of wall axes, door position resolution, and wall solid extrusion.

## Possible Strategies
1. **Wall Network Formation**: Use `split_intersections` (from `split_axes`) and `weld_endpoints` to create `wall_network` for door position resolution.
2. **Wall Extrusion**: Generate `wall_solids` via `extrude_walls` after ensuring `wall_footprints` are built.
3. **Door Position Resolution**: Resolve door positions using `resolve_door_positions` with `wall_network` and `assembled_plan`.
4. **Openings Cut**: Execute `cut_openings` to produce `walls_with_openings` after resolving door positions.

## Retrieved Lessons
- **dependency-fp11-r16**: Requires `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` sequence for `walls_with_openings`.
- **sequential-model-assembly**: Emphasizes strict sequential execution; missing predecessors void the workflow.
- **dependency-fp11-r06**: Confirms `resolve_door_positions` needs `assembled_plan` and `wall_axes`.

## Execution Checklist
1. **Confirm Inputs**: 
   - `split_axes` (from starting stock)
   - `assembled_plan` (from starting stock)
   - `wall_axes` (from starting stock)
2. **Weld Endpoints**: 
   - Use `weld_endpoints` on `split_axes` to produce `wall_network`.
3. **Build Wall Footprints**: 
   - Execute `build_wall_footprints` to generate `wall_footprints`.
4. **Extrude Walls**: 
   - Run `extrude_walls` with `wall_footprints` to create `wall_solids`.
5. **Resolve Door Positions**: 
   - Call `resolve_door_positions` using `wall_network` and `assembled_plan` to get `door_positions`.
6. **Cut Openings**: 
   - Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
7. **Submission**: 
   - Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Missing Dependencies**: If `wall_network` or `wall_solids` are missing, reorder steps or investigate missing intermediate outputs.
- **Calibration**: Ensure `assembled_plan` and `wall_axes` are valid; recalibrate if discrepancies arise.
- **Resource Limits**: Monitor `work_units` (12 available) and `remaining_calls` (14) to avoid exceeding limits during processing.
Current observations and environment feedback always override this skill.