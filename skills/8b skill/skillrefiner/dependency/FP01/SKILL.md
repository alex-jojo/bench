---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Mandatory Processing Sequence
1. **Calibration and Assembly** must precede wall operations:
   - `calibrate_east_sheet` and `calibrate_west_sheet` must execute before `stitch_sheets` (assembled_plan) due to FP01/R08 and FP01/R17
   - `assembled_plan` is prerequisite for `extract_wall_axes` (FP01/R01, R12, R14)

2. **Wall Network Formation** requires:
   - `split_intersections` → `weld_endpoints` → `resolve_door_positions` (FP01/R14, R16, R18)
   - `weld_endpoints` must execute before `trace_rooms` (FP01/R02, R12, R20)

3. **Wall Construction and Openings** requires:
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (FP01/R05, R09, R10, R18)
   - `cut_openings` requires both `wall_solids` and `door_positions` (FP01/R09, R10, R14)

4. **Floor Slabs** require:
   - `trace_rooms` → `build_floor_slabs` (FP01/R02, R09, R12, R20)
   - `room_boundaries` is prerequisite for `build_floor_slabs` (FP01/R02, R12, R20)

5. **Terminal Acceptance** requires all these outputs:
   - `floor_slabs` (from `build_floor_slabs`)
   - `walls_with_openings` (from `cut_openings`)
   - `room_boundaries` (from `trace_rooms`)
   - `assembled_plan` (from `stitch_sheets`)

### Rejected Operations
- `resolve_door_positions` without `split_intersections`/`weld_endpoints` (FP01/R13, R17)
- `cut_openings` without `extrude_walls` (FP01/R04, R17)
- `build_floor_slabs` without `trace_rooms` (FP01/R06, R15)
- `publish` without all required outputs (FP01/R03, R07, R08, R11, R15, R19)

### Starting Stock
- `assembled_plan` (from `stitch_sheets`)
- `split_axes` (from `split_intersections`)
- `wall_axes` (from `extract_wall_axes`)

### Successful Operations
- `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (FP01/R02, R12, R20)
- `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings` (FP01/R05, R10, R14, R18)
- `calibrate_east_sheet`/`calibrate_west_sheet` → `stitch_sheets` (FP01/R01, R05, R12)

### Terminal Acceptance
- `publish` only when all required outputs are present (FP01/R09, R10, R12, R14, R18, R20)

### Conflicts Resolved
- `assembled_plan` in starting_stock does not bypass calibration requirements (FP01/R08, R17)
- `split_axes` in starting_stock does not replace `split_intersections` (FP01/R14, R16)

### Unresolved
- Whether `calibrate_mosaic` affects sequence (no evidence in traces)

## Acceptance Requirements
- `floor_slabs` (build_floor_slabs)
- `walls_with_openings` (cut_openings)
- `room_boundaries` (trace_rooms)
- `assembled_plan` (stitch_sheets)

