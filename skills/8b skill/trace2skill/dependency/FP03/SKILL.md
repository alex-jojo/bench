---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify inventory with `inspect` before using `publish`. Ensure all required outputs (`walls_with_openings`, `floor_slabs`, `door_positions`, `assembled_plan`, `east_metric`, `west_metric`, `metric_mosaic`) are present. Follow critical sequences: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`. Validate prerequisites: Confirm `wall_solids` exists before `cut_openings`, `wall_axes` before `split_intersections`. Use `inspect` to trace missing steps via `episode_completed_operations` and confirm `available_outputs` match deliverable requirements.

⚠️ Failure warning: Do not skip calibration steps, axis splitting, or wall network formation. These prevent disconnected spatial data that would break door position resolution.



## New Section

## Validation Checkpoints
Before `publish`, ensure:
- `walls_with_openings` is in inventory
- `floor_slabs` and `room_boundaries` are validated
- No previous operations failed
- All required outputs from initial inventory are accounted for
- `wall_network` is fully formed before tracing rooms
- `assembled_plan` alignment is verified
- Calibration steps (east/west sheets) are not skipped
## Learning objective

## Critical Processing Sequence
Always follow: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.

## New Section

## Required Output Validation
Before using `publish`, confirm inventory contains:
- `walls_with_openings` (requires `extrude_walls` and `cut_openings`)
- `assembled_plan` (from `stitch_sheets`)
- All calibration artifacts (`east_metric`, `west_metric`, `metric_mosaic`)
- `floor_slabs` (via `build_floor_slabs`)
- `door_positions` (from `resolve_door_positions`)