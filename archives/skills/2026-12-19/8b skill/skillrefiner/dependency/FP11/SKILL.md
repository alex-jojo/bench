---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **split_intersections** must precede **weld_endpoints** (FP11/R01, FP11/R20) to form wall_network prerequisite for trace_rooms (FP11/R12, FP11/R13)
- **resolve_door_positions** requires **split_intersections** and **weld_endpoints** (FP11/R12) to locate openings in model coordinates
- **cut_openings** must occur before **publish** (FP11/R04, FP11/R17) to generate walls_with_openings
- **build_floor_slabs** requires **trace_rooms** (FP11/R01, FP11/R13) which needs wall_network from weld_endpoints
- **extrude_walls** requires **build_wall_footprints** (FP11/R05, FP11/R10) and **wall_solids** must exist before cut_openings (FP11/R10, FP11/R16)
- **door_positions** is mandatory for publication (FP11/R06, FP11/R15) and cannot be derived from other tools
- **complete_model** requires floor_slabs (build_floor_slabs), wall_solids (extrude_walls), and wall_footprints (build_wall_footprints) (FP11/R02, FP11/R07, FP11/R19)
- **stitch_sheets** requires both east_metric and west_metric calibration (FP11/R03)
- **trace_rooms** needs wall_network from weld_endpoints (FP11/R13, FP11/R14)

## Acceptance requirements
- **publish** only succeeds when all required outputs (walls_with_openings, floor_slabs, wall_solids, door_positions) are present
- **walls_with_openings** depends on resolve_door_positions and cut_openings (FP11/R16, FP11/R17)
- **floor_slabs** requires trace_rooms and build_floor_slabs (FP11/R01, FP11/R13)
- **wall_solids** must be generated via extrude_walls after build_wall_footprints (FP11/R05, FP11/R10)

## Terminal acceptance
- **publish** ends the order only when all deliverable prerequisites are met
- Missing any of build_floor_slabs, extrude_walls, or build_wall_footprints guarantees publication failure (FP11/R02, FP11/R07, FP11/R19)

## Conflicts
- No evidence supports skipping resolve_door_positions or cut_openings for publication (FP11/R06, FP11/R15, FP11/R17)
- No alternative pathways exist for door_positions (FP11/R06)

