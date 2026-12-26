---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock Requirements
- **assembled_plan** requires **east_metric** and **west_metric** (via calibrate_east_sheet and calibrate_west_sheet if missing)
- **wall_network** may be present in starting_stock (avoids need for weld_endpoints)

### Mandatory Sequences
#### For **floor_slabs** delivery:
1. **weld_endpoints** (requires split_axes from split_intersections) → produces wall_network
2. **build_wall_footprints** (requires wall_network) → produces wall_footprints
3. **trace_rooms** (requires wall_footprints) → produces room_boundaries
4. **build_floor_slabs** (requires room_boundaries) → produces floor_slabs

#### For **walls_with_openings** delivery:
1. **extrude_walls** (requires wall_footprints) → produces wall_solids
2. **resolve_door_positions** (requires wall_network) → produces door_positions
3. **cut_openings** (requires wall_solids and door_positions) → produces walls_with_openings

### Terminal Acceptance Requirements
- **complete_model** requires **floor_slabs** AND **walls_with_openings** in inventory
- **walls_with_openings** requires **extrude_walls** and **cut_openings** executed (trace_rooms and floor_slabs are irrelevant)
- **floor_slabs** requires **build_floor_slabs** executed (room_boundaries must be present)

### Rejected Operations
- **trace_rooms** fails if **walls_with_openings** is the deliverable (FP05/R10)
- **build_floor_slabs** fails if **room_boundaries** are missing (FP05/R13)
- **cut_openings** fails if **wall_solids** or **door_positions** are missing (FP05/R17)

### Exceptions
- **stitch_sheets** is skipped if **assembled_plan** is in starting_stock
- **calibrate_east_sheet**/calibrate_west_sheet are skipped if their metrics are in starting_stock
- **resolve_door_positions** is optional if **door_positions** is in starting_stock
