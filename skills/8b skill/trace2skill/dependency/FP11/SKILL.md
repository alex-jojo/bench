---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisite Check Protocol
- Inspect inventory for all required outputs before using `publish`
- Critical outputs like `floor_slabs`, `walls_with_openings`, and `door_positions` must be confirmed
- Implement checklist: 1) Inspect inventory for required outputs 2) Confirm processing chain completeness 3) Execute `inspect` before critical operations to verify input requirements

## Workflow Execution Protocol
1. Follow this verified workflow: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
2. Each step depends on prior outputs; do not skip or reorder steps
3. Execute `build_floor_slabs`, `extrude_walls`, and `resolve_door_positions` in sequence
4. Only call `publish` when inventory includes `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`
5. Always inspect available_outputs before processing; failed dependencies invalidate the workflow — restart from last confirmed inventory state

## Critical Workflows

### Calibration and Assembly
1. Calibrate fragments: `calibrate_east_sheet` → `east_metric`; `calibrate_west_sheet` → `west_metric`
2. Assemble plan: `stitch_sheets` requires both `east_metric` and `west_metric`

### Wall Network Construction
1. Extract axes: `extract_wall_axes` → `wall_axes`
2. Process intersections: `split_intersections` → `split_axes`
3. Weld endpoints: `weld_endpoints` → `wall_network`
4. Trace rooms: `trace_rooms` → `room_boundaries` (required for door resolution)

### Door Position Resolution
1. Resolve positions: `resolve_door_positions` requires `assembled_plan` and `wall_network`
2. Validate dependencies before `publish`

### Validation Checkpoints
- Confirm all required outputs (e.g., `walls_with_openings`) are present before submission
- Verify initial inventory completeness by cross-referencing starting_stock with required inputs
- Ensure `assembled_plan` depends on both metric sheets; `wall_network` requires split axes and welded endpoints
- Check dependency availability before critical operations: `resolve_door_positions` requires `room_boundaries` (from `trace_rooms`) and existing metrics (`east_metric`/`west_metric` from starting_stock)
- Confirm inventory contains: `assembled_plan`, `door_positions`, `east_metric`, `floor_slabs`, `room_boundaries`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_solids`, `walls_with_openings`, `west_metric` before publishing
