# Comprehensive Floor-Plan Modeling

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model by sequentially calibrating fragments, assembling structural elements, resolving door openings, and validating all required outputs.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align east/west fragments with the assembled plan.
2. **Assemble Plan**: Apply `stitch_sheets` to combine fragments into a unified `assembled_plan`.
3. **Extract Wall Axes**: Use `extract_wall_axes` and `split_intersections` to define wall network geometry.
4. **Refine Walls**: Process `weld_endpoints` to connect wall axes, then `extrude_walls` to create full-height wall solids.
5. **Resolve Openings**: Use `trace_rooms` to identify room boundaries, then `resolve_door_positions` to locate door openings.
6. **Modify Walls**: Apply `cut_openings` to incorporate door positions into walls.
7. **Build Floors**: Use `build_floor_slabs` to generate floor slabs based on room boundaries.
8. **Finalize**: Validate all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) before publishing.

## Retrieved Lessons
- **Calibration Sequence**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` to ensure fragment alignment (dependency-fp04-r16).
- **Wall Network Workflow**: `extract_wall_axes → split_intersections → weld_endpoints` establishes the wall network required for door positioning (dependency-fp04-r01).
- **Door Opening Process**: `trace_rooms → resolve_door_positions → cut_openings` reliably produces `walls_with_openings` (dependency-fp04-r05).
- **Resource Efficiency**: Avoid redundant steps (e.g., reusing `assembled_plan` from starting stock) to conserve work units (dependency-fp04-r16).

## Execution Checklist
1. **Calibrate Fragments**: 
   - `calibrate_east_sheet` (produces `east_metric`)
   - `calibrate_west_sheet` (produces `west_metric`)
2. **Assemble Plan**: 
   - `stitch_sheets` (produces `assembled_plan`)
3. **Extract Wall Axes**: 
   - `extract_wall_axes` (produces `wall_axes`)
   - `split_intersections` (produces `split_axes`)
4. **Refine Walls**: 
   - `weld_endpoints` (produces `wall_network`)
   - `extrude_walls` (produces `wall_solids`)
5. **Resolve Openings**: 
   - `trace_rooms` (produces `room_boundaries`)
   - `resolve_door_positions` (produces `door_positions`)
6. **Modify Walls**: 
   - `cut_openings` (produces `walls_with_openings`)
7. **Build Floors**: 
   - `build_floor_slabs` (produces `floor_slabs`)
8. **Validate and Publish**: 
   - `inspect` (verify `floor_slabs`, `walls_with_openings`, `assembled_plan` in `available_outputs`)
   - `publish` (submit when all required outputs are confirmed)

## Cautions
- **No Redundancy**: Do not re-run `calibrate_east_sheet`/`calibrate_west_sheet` after `stitch_sheets` (already calibrated).
- **Inventory Consistency**: Ensure `assembled_plan` and `metric_mosaic` from starting stock are used as base for calibration.
- **Door Positioning**: `resolve_door_positions` requires `wall_network` and `room_boundaries` from prior steps.
- **Final Validation**: Use `inspect` to confirm `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in `available_outputs` before `publish`.
- **Work Unit Management**: Each tool consumes 1 work unit; avoid overusing resources if calls/units are limited.

Current observations and environment feedback always override this skill.