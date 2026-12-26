---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### 1. Floor Slab Production
- **Prerequisites**: `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) as prerequisites.
- **Calibration**: `calibrate_east_sheet`/`calibrate_west_sheet` are optional if `east_metric`/`west_metric` are present in starting_stock.
- **Exception**: If `floor_slabs` is in starting_stock, skip `build_floor_slabs`.

### 2. Wall Openings Production
- **Sequence**: To produce `walls_with_openings`, execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` if `wall_footprints`/`wall_solids` are missing from starting_stock.
- **Dependency**: `resolve_door_positions` requires prior completion of `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`.

### 3. Publication Requirements
- **Terminal Acceptance**: `publish` requires `walls_with_openings` (produced by `cut_openings`) and optionally `floor_slabs` if not in starting_stock.
- **Failure Case**: If `walls_with_openings` is missing at submission, `publish` fails regardless of other artifacts (FP11/R04, R06, R15).

### 4. Sheet Calibration
- **Mandatory Stitching**: `stitch_sheets` is required if `assembled_plan` is not in starting_stock.
- **Calibration Skip**: `calibrate_east_sheet`/`calibrate_west_sheet` are skipped if `east_metric`/`west_metric` are already present (FP11/R13, R20).

### 5. Room Boundaries
- **Sequence**: `weld_endpoints` → `trace_rooms` is mandatory for `room_boundaries` (FP11/R01, R13, R20).
- **Exception**: If `room_boundaries` is in starting_stock, skip `trace_rooms`.

### 6. Door Positioning
- **Dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) and `split_axes` (from `split_intersections`).
- **Failure**: Missing `door_positions` voids the order (FP11/R06, R11, R15).
