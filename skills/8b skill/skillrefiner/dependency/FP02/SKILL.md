---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### 1. walls_with_openings requires:
- **extrude_walls** (produces wall_solids) must precede **cut_openings** (FP02/R09/R12/R17/R20)
- **resolve_door_positions** (produces door_positions) must precede **cut_openings** (FP02/R09/R12/R17/R20)
- **build_wall_footprints** must precede **extrude_walls** (FP02/R06/R14/R18)
- **split_intersections** and **weld_endpoints** create required wall_network for door position resolution (FP02/R01 vs R14/R18)

### 2. floor_slabs requires:
- **trace_rooms** (produces room_boundaries) must precede **build_floor_slabs** (FP02/R05/R11/R17)
- **trace_rooms** requires **wall_network** from **split_intersections** and **weld_endpoints** (FP02/R05/R11)
- **wall_network** is prerequisite for **trace_rooms** in all workflows (FP02/R05/R11)

### 3. complete_model requires:
- **assembled_plan** (from stitch_sheets)
- **door_positions** (from resolve_door_positions)
- **floor_slabs** (from build_floor_slabs)
- **walls_with_openings** (from cut_openings)
- **room_boundaries** (from trace_rooms)
- **metric_mosaic** (optional if in starting_stock; calibrate tools not mandatory for complete_model) (FP02/R01/R05/R09/R11/R12/R17/R20)

### 4. Mandatory steps:
- **resolve_door_positions** is required for door_positions (FP02/R07/R13/R19)
- **build_floor_slabs** is mandatory for complete_model (FP02/R02/R05/R08/R15/R16/R18)
- **extrude_walls** must precede **cut_openings** (FP02/R03/R10/R19)

### 5. Terminal acceptance:
- **publish** requires all deliverables (assembled_plan, door_positions, floor_slabs, walls_with_openings, room_boundaries) to be present (FP02/R09/R12/R17/R20)
- **calibrate_east_sheet/west_sheet** are optional if metric_mosaic is in starting_stock (FP02/R01/R05/R09/R11/R12/R17/R20)

## Exceptions
- Calibration tools are not mandatory for complete_model (FP02/R20)
- **split_intersections** and **weld_endpoints** are prerequisites for wall_network but not universally required (FP02/R01 vs R14/R18)

## Conflicts
- **resolve_door_positions** is required for door_positions (FP02/R07/R13/R19)
- **build_floor_slabs** is required for complete_model (FP02/R02/R05/R08/R15/R16/R18)

