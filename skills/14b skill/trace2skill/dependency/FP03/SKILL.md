---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Output Mapping
- `walls_with_openings` → `cut_openings` (requires wall_solids + door_positions)
- `floor_slabs` → `build_floor_slabs` (requires room_boundaries + wall_network)
- `assembled_plan` → `stitch_sheets` (requires east_metric + west_metric)
- `metric_mosaic` → `calibrate_mosaic` (requires assembled_plan + east/west_metric)
- Always map required deliverables to their producing tools explicitly.


## Inspection Checkpoints
- After wall footprint creation: Confirm `wall_footprints` validity
- After extrusion: Validate `wall_solids` existence
- After door positioning: Ensure `door_positions` is available
- Before publication: Verify `walls_with_openings` is present in available_outputs
- Use `inspect` after every 3 steps to track inventory state.


## Submission Verification
- Only execute `publish` when:
  - `floor_slabs` (from build_floor_slabs) is confirmed
  - `walls_with_openings` (from cut_openings) is confirmed
  - All dependencies (room_boundaries, wall_network, door_positions) are validated
- Use `inspect` to verify inventory and pending operations before final submission.


## Dependency Validation
- `walls_with_openings` requires wall_solids (from extrude_walls) and door_positions (from resolve_door_positions)
- `floor_slabs` requires room_boundaries (from trace_rooms) and wall_network (from weld_endpoints)
- `metric_mosaic` requires assembled_plan (from stitch_sheets) and east/west_metric (from calibration tools)
- Always validate these chains using `inspect` after each critical step.


## Critical Workflow Steps
### Calibration & Assembly
- Run `calibrate_east_sheet` → `stitch_sheets` (requires west_metric) → `calibrate_mosaic`
- Output: assembled_plan, metric_mosaic

### Wall Geometry Processing
- Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`
- Output: wall_network, room_boundaries

### Structural Generation
- Build floor slabs: `build_floor_slabs` (requires room_boundaries)

### Door Positioning
- Run `resolve_door_positions` (requires assembled_plan & wall_network) → `cut_openings` (requires wall_solids & door_positions)
- Output: walls_with_openings

### Finalization
- Submit only when floor_slabs and walls_with_openings are confirmed in available_outputs.


## Learning objective

## Initial Inventory Verification
1. Confirm starting_stock contains assembled_plan, east_metric, west_metric, wall_axes, split_axes, and source_sheets.
2. Use `inspect` to identify pre-existing components (e.g., wall_network, room_boundaries) to skip redundant steps.
3. Validate foundational plan data (assembled_plan, split_axes, wall_footprints) is available before executing new operations.