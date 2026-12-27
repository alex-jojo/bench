---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **floor_slabs**: Must be produced by `build_floor_slabs` (no other tool generates this output). If `metric_mosaic` is in starting_stock, `calibrate_east_sheet` and `calibrate_west_sheet` are skipped.
- **walls_with_openings**: Exclusively produced by `cut_openings`, which requires `resolve_door_positions` and `wall_solids`. Skipping `cut_openings` leads to publication failure (e.g., FP04/R02, R08, R17).
- **door_positions**: Mandatory for deliverables; `resolve_door_positions` must be called (e.g., FP04/R18, R06, R13).
- **complete_model**: Requires `extrude_walls` (produces `wall_solids`), `calibrate_mosaic` or `stitch_sheets` (as per FP04/R04, R09), and `cut_openings` (for `walls_with_openings`).
- **room_boundaries**: Produced by `trace_rooms`, which is a prerequisite for `resolve_door_positions` and `cut_openings` (e.g., FP04/R05, R10).

## Starting Stock
- `floor_slabs` (from `build_floor_slabs`), `wall_solids` (from `extrude_walls`), `metric_mosaic` (if present), `assembled_plan` (if present).

## Successful Operations
- `build_floor_slabs` (for `floor_slabs`), `extrude_walls` (for `wall_solids`), `resolve_door_positions` (for `door_positions`), `cut_openings` (for `walls_with_openings`), `stitch_sheets` (if `metric_mosaic` is missing).

## Rejected Operations
- `calibrate_east_sheet`/`calibrate_west_sheet` if `metric_mosaic` is in starting_stock.
- `cut_openings` skipped in FP04/R02/R08/R17 (leads to publication failure).

## Terminal Acceptance
- All required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) must be in confirmed inventory. Use `publish` only when `complete_model` is confirmed (e.g., FP04/R03, R10, R14).

## Key Observations
- FP04/R02: `cut_openings` missing → `walls_with_openings` not present → publication failure.
- FP04/R09: `extrude_walls` missing → `wall_solids` not present → publication failure.
- FP04/R04: `calibrate_mosaic`/`stitch_sheets` missing → `complete_model` not confirmed.
- FP04/R18: `resolve_door_positions` missing → `door_positions` not present → publication failure.
- FP04/R17: `cut_openings` not called → `walls_with_openings` not produced.

confidence:0.95