---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Inventory Optimization
Before processing, inspect starting_stock for pre-supplied outputs (e.g., assembled_plan, east_metric). Avoid redundant operations like extrude_walls or stitch_sheets if their outputs are already available. Use the inspect tool to validate required inputs before committing calls.


## Submission Validation
Before `publish`:
1. Confirm availability of: `walls_with_openings`, `floor_slabs`, `room_boundaries`
2. Verify zero remaining work units
3. Use `inspect` to confirm inventory completeness
4. Ensure `metric_mosaic` is calibrated if required

## Submission Safeguards
- Only call `publish` when all required outputs for the deliverable are confirmed in available_outputs.
- If `inspect` reveals missing prerequisites, pause submission and complete missing steps (e.g., `resolve_door_positions` for `cut_openings`).
- Avoid unrelated workflows (e.g., calibration tasks are only needed for `assembled_plan` or `metric_mosaic`).


## Output-to-Tool Mapping
- **Critical Output Sources**:
  - `door_positions` is generated exclusively by `resolve_door_positions` (do not assume from `wall_network` or `wall_footprints`)
  - `floor_slabs` requires `build_floor_slabs`
  - `walls_with_openings` requires `cut_openings` after `extrude_walls`

- **Pre-Submission Validation**:
  - Use `inspect` to confirm all required outputs are present in available_outputs.
  - Avoid skipping steps (e.g., `resolve_door_positions` is mandatory for `cut_openings`).


## Calibration & Starting Stock Utilization
1. Check starting_stock for pre-existing `east_metric`/`west_metric` before calibrating
2. Calibrate fragments only if missing: `calibrate_east_sheet` → `calibrate_west_sheet`
3. Combine with `stitch_sheets` to produce `assembled_plan`

## Structural Construction Sequence
1. `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
2. `trace_rooms` → `build_floor_slabs` (requires `room_boundaries`)

## Wall Network Construction
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`)

## Door Integration Workflow
1. `resolve_door_positions` → `cut_openings` → `trace_rooms` (ensures door alignment with room boundaries)


## Critical Workflow Steps
1. Execute `stitch_sheets` first to combine east/west fragments into an assembled plan.
2. Process wall axes through `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create a wall network.
3. Use `trace_rooms` to generate room boundaries required for `build_floor_slabs`.
4. Finalize with `publish` after all dependencies are confirmed.

## Dependency Rules
- `build_floor_slabs` requires `room_boundaries` as input
- `stitch_sheets` must precede all plan-dependent operations
- Wall network construction (axes → split → weld) is atomic and must complete before room tracing
