name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Key dependencies
1. **floor_slabs** requires **trace_rooms** → **build_floor_slabs** (FP01/R02, FP01/R12, FP01/R20)
2. **walls_with_openings** requires **cut_openings** (wall_solids + door_positions) (FP01/R05, FP01/R09, FP01/R10, FP01/R14, FP01/R18)
3. **door_positions** requires **resolve_door_positions** → **wall_network** (extract_wall_axes → split_intersections → weld_endpoints) (FP01/R01, FP01/R16, FP01/R18)
4. **wall_solids** requires **extrude_walls** (FP01/R05, FP01/R09, FP01/R10, FP01/R14)
5. **assembled_plan** requires **stitch_sheets** (FP01/R02, FP01/R12, FP01/R19)

## Mandatory steps
- **build_floor_slabs** is required for complete_model (FP01/R03, FP01/R15)
- **cut_openings** and **resolve_door_positions** are required for walls_with_openings (FP01/R04, FP01/R11, FP01/R13, FP01/R17)
- **extrude_walls** is required for wall_solids (FP01/R08, FP01/R19)

## Acceptance criteria
- **publish** requires: floor_slabs, walls_with_openings, room_boundaries (FP01/R02, FP01/R09, FP01/R10, FP01/R14, FP01/R18)
- **calibrate_east_sheet** is optional if west_metric is in starting_stock (FP01/R02)

## Processing sequence
1. **stitch_sheets** → **assembled_plan**
2. **extract_wall_axes** → **split_intersections** → **weld_endpoints** → **wall_network**
3. **trace_rooms** → **build_floor_slabs**
4. **extrude_walls** → **wall_solids**
5. **resolve_door_positions** → **door_positions**
6. **cut_openings** → **walls_with_openings**
7. **publish** (when all required outputs are available)

## Exceptions
- **calibrate_east_sheet** can be skipped if west_metric is in starting_stock (FP01/R02)
- **wall_network** must precede **resolve_door_positions** (FP01/R01, FP01/R16, FP01/R18)

## Conflicts resolved
- **FP01/R03** confirms build_floor_slabs is mandatory
- **FP01/R04** confirms cut_openings is required for walls_with_openings
- **FP01/R13** confirms resolve_door_positions is required for door_positions
- **FP01/R19** confirms extrude_walls is required for wall_solids