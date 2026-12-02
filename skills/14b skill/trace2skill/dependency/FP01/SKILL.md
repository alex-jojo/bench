---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Calibration Sequence
Calibrate individual drawing fragments (east_sheet and west_sheet) using `calibrate_east_sheet` and `calibrate_west_sheet` before executing `stitch_sheets`. This ensures spatial alignment of metrics before assembly.

## Geometric Processing Order
Process wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) sequentially to build a valid wall network. This provides necessary intermediate outputs for door positioning and wall extrusion.

## Structural Foundations
Build wall footprints (`build_wall_footprints`) and extrude walls (`extrude_walls`) before modifying them with openings (`cut_openings`). Foundational geometry must be complete before applying modifications.

## Processing Dependency Chains
Always complete these chains:
- **floor_slabs** requires: `assembled_plan` → `trace_rooms` → `build_floor_slabs`
- **walls_with_openings** requires: `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **door_positions** requires: `wall_solids` (from `extrude_walls`) → `resolve_door_positions`
- **metric_mosaic** requires: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`
- **split_axes** requires: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `wall_network`

## Inventory Validation Checklist
1. Use `inspect` after major steps (e.g., wall_axes → split_axes → wall_network) to confirm inventory completeness.
2. Before `cut_openings`, ensure `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) exist.
3. Before publishing, confirm:
   - `walls_with_openings` exists (requires `wall_solids` and `door_positions`)
   - `metric_mosaic` exists (requires `assembled_plan`, `east_metric`, `west_metric`)
   - `floor_slabs` exists (requires `room_boundaries` from `trace_rooms`)
4. Check `starting_stock` to avoid redundant processing.

## Submission Verification
Before `publish`, use `inspect` to validate:
- All deliverable prerequisites (e.g., `floor_slabs`, `walls_with_openings`) are in `available_outputs`
- Dependencies are fully completed (e.g., `extrude_walls` → `resolve_door_positions` → `cut_openings`)
- No pending operations are missing
- `room_boundaries` and `wall_solids` are explicitly present
