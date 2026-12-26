---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Required Deliverables and Prerequisites
### 1. `walls_with_openings`
- **Mandatory sequence**: `build_wall_footprints` → `extrude_walls` → `cut_openings` (FP10/R05, R12, R18)
- **`resolve_door_positions`**: Optional if `door_positions` are in starting_stock. Otherwise, required after `weld_endpoints` (FP10/R01, R13)
- **`extrude_walls`**: Requires `wall_footprints` (not `wall_network` or `split_axes`) (FP10/R05, R12)
- **`cut_openings`**: Requires `wall_solids` (from `extrude_walls`) and `door_positions` (FP10/R02, R09)

### 2. `floor_slabs`
- **Mandatory prerequisites**: `wall_network` (from `weld_endpoints` or starting_stock) and `room_boundaries` (from `trace_rooms` or starting_stock) (FP10/R03, R11)
- **`build_floor_slabs`**: Only producer of `floor_slabs` (FP10/R06, R15)
- **`trace_rooms`**: Required if `room_boundaries` are not in starting_stock (FP10/R12, R14)

### 3. `metric_mosaic` and `assembled_plan`
- If `assembled_plan` and `door_positions` are in starting_stock, skip `stitch_sheets`, `calibrate_east_sheet`, and `calibrate_west_sheet` (FP10/R14, R20)
- `calibrate_mosaic` is optional if `metric_mosaic` is in starting_stock (FP10/R01, R03)

## Terminal Acceptance Conditions
- **Publication (`publish`)**: Valid only if both `floor_slabs` and `walls_with_openings` are confirmed in available_outputs (FP10/R04, R16, R19)
- **`resolve_door_positions`**: Mandatory for `door_positions` (FP10/R07, R13). No alternative generation paths confirmed
- **`cut_openings`**: Cannot bypass `resolve_door_positions` (FP10/R13, R17)

## Unresolved Dependencies
- **`trace_rooms`**: Not universally required if `room_boundaries` are in starting_stock (FP10/R05, R12)
- **`wall_network` vs. `wall_footprints`**: `extrude_walls` strictly requires `wall_footprints` (FP10/R05, R12), but alternative paths using `wall_network` remain untested
- **`build_floor_slabs` after wall completion**: Whether `floor_slabs` can be added post-wall completion without retriggering validation checks is unconfirmed (FP10/R16)

## Conflicts and Resolutions
- **Cluster 101 vs. Cluster 2**: Confirmed that `cut_openings` and `build_floor_slabs` are mandatory for publication (FP10/R02, R04, R16)
- **Cluster 102**: Resolved that `resolve_door_positions` is the sole producer of `door_positions` (FP10/R07, R13)
- **Cluster 0**: Confirmed `build_floor_slabs` requires `wall_network` and `room_boundaries` (FP10/R03, R11)
