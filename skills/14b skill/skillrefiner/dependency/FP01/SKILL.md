---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Starting Stock Requirements
- **assembled_plan**: Required for extract_wall_axes (unless present in starting_stock)
- **east_metric/west_metric**: Optional if present in starting_stock (avoids calibrate_east_sheet/calibrate_west_sheet)
- **floor_slabs**: Mandatory if not in starting_stock (build_floor_slabs required)
- **wall_footprints**: Can be generated via build_wall_footprints or via extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints

## Successful Operations
### Floor Slabs Path
1. **stitch_sheets** → produces assembled_plan (if not in starting_stock)
2. **extract_wall_axes** → produces wall_axes (requires assembled_plan)
3. **split_intersections** → produces split_axes (requires wall_axes)
4. **weld_endpoints** → produces wall_network (requires split_axes)
5. **trace_rooms** → produces room_boundaries (requires wall_network)
6. **build_floor_slabs** → produces floor_slabs (requires room_boundaries)

### Walls with Openings Path
1. **build_wall_footprints** → produces wall_footprints (or via axes processing)
2. **extrude_walls** → produces wall_solids (requires wall_footprints)
3. **resolve_door_positions** → produces door_positions (requires wall_network)
4. **cut_openings** → produces walls_with_openings (requires wall_solids + door_positions)

## Rejected Operations
- **calibrate_east_sheet/calibrate_west_sheet**: Skipped if east_metric/west_metric are in starting_stock (FP01/R02, FP01/R14)
- **stitch_sheets**: Skipped if assembled_plan is in starting_stock (FP01/R02, FP01/R14)
- **weld_endpoints**: Required for resolve_door_positions and trace_rooms (FP01/R07, FP01/R13)
- **extrude_walls/cut_openings**: Mandatory for walls_with_openings (FP01/R04, FP01/R08, FP01/R17)
- **build_floor_slabs**: Mandatory if floor_slabs not in starting_stock (FP01/R03, FP01/R15)

## Terminal Acceptance
- **complete_model** requires both **floor_slabs** and **walls_with_openings** in available_outputs
- **walls_with_openings** is produced only by **cut_openings** (requires wall_solids + door_positions)
- **door_positions** is produced only by **resolve_door_positions** (requires wall_network)
- **floor_slabs** is produced only by **build_floor_slabs** (requires room_boundaries from trace_rooms)
- **room_boundaries** is produced only by **trace_rooms** (requires wall_network from weld_endpoints)

## Key Observations
- resolve_door_positions must execute after weld_endpoints (FP01/R07, FP01/R13)
- extrude_walls requires wall_footprints (directly or via axes processing) (FP01/R05, FP01/R09)
- cut_openings requires both wall_solids (from extrude_walls) and door_positions (from resolve_door_positions) (FP01/R04, FP01/R08)
- floor_slabs is mandatory if not in starting_stock (FP01/R03, FP01/R15)
- door_positions is the only producer of door_positions (FP01/R07, FP01/R13)
- walls_with_openings requires extrude_walls → resolve_door_positions → cut_openings (FP01/R04, FP01/R08)
- calibrate_east_sheet/calibrate_west_sheet are optional if east_metric/west_metric are in starting_stock (FP01/R02, FP01/R14)
- stitch_sheets is unnecessary if assembled_plan is in starting_stock (FP01/R02, FP01/R14)
