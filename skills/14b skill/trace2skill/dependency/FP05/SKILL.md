---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Submission Validation Protocol
1. Execute `inspect` to verify all required outputs are in `available_outputs`
2. Confirm work units ≥3 for final submission
3. Ensure no pending dependencies (e.g., `walls_with_openings` must be fully processed)
4. Never use `publish` unless:
   - All deliverables are explicitly listed in available_outputs
   - All intermediate artifacts (e.g., `split_axes`, `wall_network`) are confirmed
   - No processing steps remain unexecuted


## Inventory Optimization Rules
- Check starting_stock for pre-assembled elements: `assembled_plan`, `wall_network`, `split_axes`
- Skip calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) if `assembled_plan` exists
- Reuse existing `wall_network` to bypass `extract_wall_axes` and `weld_endpoints`
- Confirm `door_positions` is available before executing `cut_openings`
- Final submission requires both `floor_slabs` and `walls_with_openings` in confirmed inventory


## Dependency Validation Rules

- `assembled_plan` is required before extracting wall axes
- `wall_network` must exist before building wall footprints
- `room_boundaries` is mandatory for floor slab generation
- `wall_solids` and `door_positions` must be confirmed before publishing
- Use `inspect` to verify inventory state when uncertain
- Confirm all prerequisites in available_outputs before calling any processing tool


## Critical Workflow Sequences
### Floor Slab Generation
Follow this validated sequence:
1. `split_intersections` → `split_axes`
2. `weld_endpoints` → `wall_network`
3. `build_wall_footprints` → `wall_footprints`
4. `trace_rooms` → `room_boundaries`
5. `build_floor_slabs` → `floor_slabs`
6. Use `inspect` to confirm availability of `floor_slabs`, `room_boundaries`, and `wall_network` before `publish`

### Walls with Openings
Execute this processing chain:
1. `split_intersections` → `split_axes`
2. `weld_endpoints` → `wall_network`
3. `build_wall_footprints` → `wall_footprints`
4. `extrude_walls` → `wall_solids`
5. `resolve_door_positions` → `door_positions`
6. `cut_openings` → `walls_with_openings`
7. Verify `walls_with_openings` is in `available_outputs` with ≥3 work units remaining before `publish`


## Workflow Validation Framework

1. **Dependency Verification First**: Use `inspect` to confirm available_outputs contains all prerequisites for the target deliverable before executing operations. Verify input requirements using tool descriptions (e.g., `cut_openings` requires `door_positions` and `wall_solids`).
2. **Critical Path Prioritization**: Execute operations in minimal sequence required for deliverable. Example workflow for "complete_model": `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`.
3. **Inventory Validation**: Only execute operations that directly contribute to the requested output. Skip non-target operations (e.g., skip `trace_rooms` when targeting `walls_with_openings`). Use `inspect` after critical steps to validate inventory completeness.
4. **Submission Check**: Call `publish` only when all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in inventory. Map input-output relationships explicitly (e.g., `resolve_door_positions` → `door_positions`, `extrude_walls` → `wall_solids`).
