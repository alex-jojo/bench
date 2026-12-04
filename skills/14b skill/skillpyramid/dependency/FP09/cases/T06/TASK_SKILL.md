# Resolve Door Positions with Structural Base

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate required `door_positions` output by completing structural base preparation (assembled plan and processed axes) before resolving door positions.

## Possible Strategies
1. Reuse structural base preparation via fragment calibration and plan assembly
2. Extract and split wall axes as prerequisite for door positioning
3. Execute door position resolution only after structural base validation

## Retrieved Lessons
- Structural base preparation (calibration, plan assembly, axis processing) must precede door position resolution (dependency-fp09-r07)
- Assembled_plan must be created via stitch_sheets before axis extraction (process-structural-axes)
- Split_axes must be generated through extract_wall_axes and split_intersections before door positioning (dependency-fp09-r17)

## Execution Checklist
1. Verify `assembled_plan` availability:
   - If missing, execute `stitch_sheets` using `east_metric` and `west_metric` from starting_stock
2. Ensure `split_axes` availability:
   - If missing, execute `extract_wall_axes` on `assembled_plan`, then `split_intersections` on resulting axes
3. Execute `resolve_door_positions` to produce `door_positions` output
4. Confirm `door_positions` is present in inventory
5. Use `publish` to submit deliverable when all required artifacts are confirmed

## Cautions
- Avoid redundant processing of completed operations (e.g., re-calibrating sheets after stitch_sheets)
- Verify input availability before executing resolve_door_positions
- Maintain inventory state consistency across operations
- Structural base preparation must complete before door position resolution

Current observations and environment feedback always override this skill.