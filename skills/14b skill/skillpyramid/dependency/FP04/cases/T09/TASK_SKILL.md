# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model containing structurally defined rooms with floor slabs and walls with scheduled openings, using the assembled_plan and source_sheets from starting_stock.

## Possible Strategies
1. Structural Assembly Path:
   - Extract wall axes (if missing)
   - Split intersections (if missing)
   - Weld endpoints to form wall network
   - Trace room boundaries
   - Build floor slabs

2. Functional Integration Path:
   - Extrude walls to create solids
   - Resolve door positions in model coordinates
   - Cut openings in wall solids

3. Combine both paths' outputs for final model completion.

## Retrieved Lessons
- Structural-component composition methodology from *floor-plan-model-assembly-schema* requires sequential processing of wall axes, intersections, and room boundaries before floor slabs.
- Workflow sequencing from *dependency-fp04-r16* confirms floor slabs must precede wall operations, and door positioning must precede opening cuts.
- Assembly sequence validation from *dependency-fp04-r12* confirms the required order: build_wall_footprints → extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings.
- Dependency tracking from *dependency-fp04-r04* mandates verification of both floor_slabs and walls_with_openings in inventory before submission.

## Execution Checklist
1. **Inventory Check**:
   - Use `inspect` to confirm presence of `assembled_plan` and `source_sheets` in starting_stock.
   - Verify availability of `wall_axes` and `split_axes` (if missing, run `extract_wall_axes` and `split_intersections`).

2. **Structural Assembly**:
   - Run `weld_endpoints` to generate `wall_network`.
   - Execute `build_wall_footprints` to create wall footprints.
   - Run `extrude_walls` to generate `wall_solids`.
   - Use `trace_rooms` to obtain `room_boundaries`.
   - Execute `build_floor_slabs` to create `floor_slabs`.

3. **Functional Integration**:
   - Run `resolve_door_positions` using `wall_solids` and `room_boundaries` to generate `door_positions`.
   - Execute `cut_openings` on `wall_solids` with `door_positions` to produce `walls_with_openings`.

4. **Completion Verification**:
   - Confirm presence of both `floor_slabs` and `walls_with_openings` in confirmed inventory.
   - Use `publish` to export the `complete_model` deliverable.

## Cautions
- Avoid redundant processing of calibrated fragments (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) if `assembled_plan` and `source_sheets` are already aligned.
- Ensure `resolve_door_positions` is executed only after `extrude_walls` completes `wall_solids`.
- Maintain strict single-use processing order: structural assembly must complete before functional integration.
- Verify all required outputs (`floor_slabs`, `walls_with_openings`) are present in inventory before using `publish`.

Current observations and environment feedback always override this skill.