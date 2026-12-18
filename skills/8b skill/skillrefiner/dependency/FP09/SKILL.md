---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### 1. Calibration and Assembly
- Calibrate both east (calibrate_east_sheet → east_metric) and west (calibrate_west_sheet → west_metric) fragments before stitching sheets (stitch_sheets → assembled_plan). This is required in all successful workflows (FP09/R02, R11, R20).
- Assembled_plan is a prerequisite for door_positions in FP09/R01 but not tested as a prerequisite in FP09/R12.

### 2. Wall Network Formation
- Generate wall_axes (extract_wall_axes) and split_intersections (split_intersections → split_axes) before welding endpoints (weld_endpoints → wall_network). This sequence is required in FP09/R02, R11, R14, R16, R20.
- Alternative paths bypassing split_intersections remain untested (FP09/R20).

### 3. Floor Slabs and Room Boundaries
- Trace rooms (trace_rooms → room_boundaries) is required if room_boundaries are not in starting_stock (FP09/R14). This is a direct prerequisite for build_floor_slabs in all successful workflows (FP09/R02, R11, R20).
- Build_floor_slabs requires room_boundaries and wall_network (FP09/R01, R02, R16, R20).

### 4. Wall Solids and Openings
- Extrude walls (extrude_walls → wall_solids) requires build_wall_footprints (FP09/R05, R14, R18) and is mandatory for cut_openings (FP09/R05, R14, R17, R19).
- Cut_openings (→ walls_with_openings) requires wall_solids (extrude_walls) and door_positions (resolve_door_positions or starting_stock) as prerequisites in all successful workflows (FP09/R05, R14, R18, R19).
- Resolve_door_positions is mandatory if door_positions are not in starting_stock (FP09/R05, R07, R15, R17).

### 5. Publication Requirements
- Publication requires both floor_slabs (build_floor_slabs) and walls_with_openings (cut_openings) in all terminal sequences (FP09/R16, R20, R18).
- walls_with_openings is a mandatory output for publication, requiring explicit generation via cut_openings (FP09/R17, R19).
- door_positions is a mandatory prerequisite for publication, requiring resolve_door_positions (FP09/R07, R15, R17).

### 6. Unresolved Dependencies
- wall_network can be generated via weld_endpoints acting on wall_solids or split_axes (FP09/R01, R12), but no single path is universally validated.
- build_wall_footprints is not universally required but may be necessary if wall_footprints are not derived from other steps (FP09/R10, R11).

## Acceptance
- Use publish only when all required outputs (floor_slabs, walls_with_openings) are confirmed in available_outputs.
- Reject any workflow missing floor_slabs (FP09/R03, R06, R13) or walls_with_openings (FP09/R04, R17, R19).

## Terminal Conditions
- Success requires: floor_slabs (build_floor_slabs), walls_with_openings (cut_openings), and publication (publish) in sequence.
- Failure occurs if any prerequisite is missing (e.g., FP09/R07 lacking door_positions, FP09/R17 lacking wall_solids).

