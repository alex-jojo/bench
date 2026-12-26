# Sequence-Based Wall Opening Cutting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in walls to produce the deliverable `walls_with_openings`, following a sequential workflow that ensures spatial coherence and proper tool application.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids (`wall_solids`) if not already available in the inventory.
2. **Resolve Door Positions**: Apply `resolve_door_positions` to locate openings in model coordinates using existing wall axes and network.
3. **Cut Openings**: Execute `cut_openings` to finalize the deliverable `walls_with_openings`.
4. **Publish**: Confirm all required artifacts are in the inventory and use `publish` to end the work order.

## Retrieved Lessons
- **dependency-fp05-r09**: Sequential assembly workflow (extrude_walls → resolve_door_positions → cut_openings) ensures spatial coherence.
- **sequence-based-floor-plan-assembly**: Wall preparation (extrude_walls) and door positioning (resolve_door_positions) are critical steps before cutting.
- **dependency-fp05-r06**: The sequence `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` is validated for success.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_solids` are available. If not, run `extrude_walls` to generate them.
2. **Resolve Door Positions**: Run `resolve_door_positions` to locate openings in model coordinates using `wall_axes` and `wall_network`.
3. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings`.
4. **Verify Output**: Ensure `walls_with_openings` is in `available_outputs`.
5. **Publish**: Use `publish` to finalize the deliverable when all requirements are met.

## Cautions
- **Single-Use Processing**: Do not repeat `extrude_walls` or `cut_openings` if already completed.
- **Input Availability**: Ensure `wall_solids` and `door_positions` are available before proceeding.
- **Inventory Validation**: Only publish when `walls_with_openings` is confirmed in `available_outputs`.
- **Resource Constraints**: Monitor work units and release candidates to avoid irreversible failures.

Current observations and environment feedback always override this skill.