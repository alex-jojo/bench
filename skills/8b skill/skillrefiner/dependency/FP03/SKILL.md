---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `assembled_plan` (from stitch_sheets or starting_stock)
- `wall_network` (from weld_endpoints or starting_stock)
- `wall_footprints` (from build_wall_footprints)
- `wall_solids` (from extrude_walls)
- `east_metric`/`west_metric` (from calibrate_east_sheet/calibrate_west_sheet or starting_stock)

### Mandatory Operations
1. **`build_floor_slabs`** requires:
   - `trace_rooms` (from trace_rooms)
   - `wall_network` (from weld_endpoints)
   - `room_boundaries` (from trace_rooms)

2. **`cut_openings`** requires:
   - `wall_solids` (from extrude_walls)
   - `door_positions` (from resolve_door_positions)

3. **`resolve_door_positions`** requires:
   - `split_axes` (from split_intersections)
   - `room_boundaries` (from trace_rooms)

4. **`publish`** requires:
   - `resolve_door_positions`
   - `build_floor_slabs`
   - `cut_openings`
   - `walls_with_openings` (from cut_openings)

### Conditional Operations
- `calibrate_east_sheet`/`calibrate_west_sheet` are required **only if** `assembled_plan` is not in starting_stock.
- `split_intersections` is optional but required in workflows where `wall_network` is not pre-existing.
- `trace_rooms` is mandatory for `build_floor_slabs` but may be skipped if `room_boundaries` are derived from other sources.

### Terminal Acceptance
- **Publication succeeds** only when:
  - `walls_with_openings` is in inventory
  - `floor_slabs` is in inventory
  - `door_positions` is in inventory
  - All prerequisites for `cut_openings` and `build_floor_slabs` are fulfilled

### Rejected Scenarios
- **Missing `walls_with_openings`** (e.g., FP03/R04, R08, R17) invalidates publication
- **Missing `door_positions`** (e.g., FP03/R06, R15) prevents opening creation
- **Missing `floor_slabs`** (e.g., FP03/R07, R10, R19) fails final deliverable

### Unresolved Branches
- `split_intersections` may be skipped if `wall_network` is pre-existing (low confidence: 0.7)
- `calibrate_mosaic` is optional for publication (confirmed in FP03/R18)

