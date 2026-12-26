---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Floor Slabs Deliverable
1. **Assembled Plan Prerequisite**:
   - If `assembled_plan` is not in starting_stock:
     - Execute `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` to produce `assembled_plan`.
   - Else, skip calibration steps.

2. **Wall Axes Extraction**:
   - `extract_wall_axes` requires `assembled_plan` (from step 1 or starting_stock) → produces `wall_axes`.

3. **Axis Splitting**:
   - `split_intersections` → produces `split_axes` (required for `weld_endpoints`).

4. **Wall Network Formation**:
   - `weld_endpoints` requires `split_axes` → produces `wall_network` (prerequisite for `trace_rooms`).

5. **Room Boundaries**:
   - `trace_rooms` requires `wall_network` → produces `room_boundaries` (mandatory input for `build_floor_slabs`).

6. **Floor Slabs Construction**:
   - `build_floor_slabs` requires `room_boundaries` → produces `floor_slabs` (required for publication).

### Walls With Openings Deliverable
1. **Wall Solids Generation**:
   - `extrude_walls` requires `wall_footprints` (from `build_wall_footprints` or `wall_network` in starting_stock) → produces `wall_solids` (prerequisite for `cut_openings`).

2. **Door Positioning**:
   - `resolve_door_positions` requires `assembled_plan` (from step 1) and `split_axes` (from step 3) → produces `door_positions` (prerequisite for `cut_openings`).

3. **Cut Openings**:
   - `cut_openings` requires `wall_solids` (from step 1) and `door_positions` (from step 2) → produces `walls_with_openings` (required for publication).

### Publication Requirements
- `publish` requires both `floor_slabs` and `walls_with_openings` in available_outputs.
- `cut_openings` and `build_floor_slabs` are mandatory for deliverable acceptance.
- `calibrate_mosaic` and `cut_openings` are not required for `floor_slabs` deliverable (FP03/R20).
- `resolve_door_positions` is not required for `floor_slabs` (FP03/R10).

### Conflict Resolution
- **FP03/R14 vs FP03/R16**: `extrude_walls` may use `wall_network` or `wall_footprints` as input. If `wall_network` is in starting_stock, skip `build_wall_footprints`.
- **FP03/R19**: `wall_footprints` alone are insufficient; `extrude_walls` must precede `cut_openings`.
- **FP03/R06**: Missing `resolve_door_positions` causes failure even if `assembled_plan` exists.
