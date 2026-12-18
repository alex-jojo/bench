# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by sequentially calibrating drawing fragments, extracting structural elements, extruding walls with openings, and generating floor slabs while maintaining processing order constraints.

## Possible Strategies
1. Calibrate both east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`
2. Stitch fragments into an assembled plan with `stitch_sheets`
3. Extract and process wall axes with `extract_wall_axes` → `split_intersections` → `weld_endpoints`
4. Extrude wall footprints into solids with `extrude_walls`
5. Resolve door positions with `resolve_door_positions` → cut openings with `cut_openings`
6. Trace rooms with `trace_rooms` → build floor slabs with `build_floor_slabs`
7. Verify all required outputs before final publication

## Retrieved Lessons
- **Floor slabs are mandatory**: `build_floor_slabs` must execute before `publish` (dependency-fp01-r03)
- **Wall extrusion dependency**: `extrude_walls` must precede `cut_openings` and `resolve_door_positions` (dependency-fp01-r08)
- **Sequential processing**: Calibration → wall network → structural definition → floor slabs (hierarchical-model-completion-workflow)

## Execution Checklist
1. **Calibrate west fragment** (`calibrate_west_sheet`) - Required for `stitch_sheets` with existing `east_metric`
2. **Stitch sheets** (`stitch_sheets`) - Creates `assembled_plan` for coordinate alignment
3. **Extract wall axes** (`extract_wall_axes`) - Produces `wall_axes` for structural analysis
4. **Split intersections** (`split_intersections`) - Generates `split_axes` for network refinement
5. **Weld endpoints** (`weld_endpoints`) - Creates `wall_network` for coherent walls
6. **Extrude walls** (`extrude_walls`) - Produces `wall_solids` for opening cuts
7. **Resolve door positions** (`resolve_door_positions`) - Maps openings to wall coordinates
8. **Cut openings** (`cut_openings`) - Creates `walls_with_openings` with door placements
9. **Trace rooms** (`trace_rooms`) - Defines `room_boundaries` for spatial completeness
10. **Build floor slabs** (`build_floor_slabs`) - Finalizes `floor_slabs` for structural base
11. **Inspect inventory** (`inspect`) - Verify all required outputs are present
12. **Publish** (`publish`) - Only when `complete_model` artifacts are confirmed

## Cautions
- **Critical order**: Repeating any operation or skipping steps (e.g., omitting `extrude_walls`) will void the candidate
- **Missing inputs**: `calibrate_west_sheet` is required since only `east_metric` is in starting_stock
- **Resource limits**: 12 work units allocated - prioritize essential operations
- **Validation**: Always inspect inventory before critical steps like `publish`

Current observations and environment feedback always override this skill.