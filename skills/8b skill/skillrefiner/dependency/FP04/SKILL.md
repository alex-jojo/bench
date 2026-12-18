---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** (from trace_rooms) and must be called after wall_solids are generated (via extrude_walls). Missing floor_slabs causes publication rejection (FP04/R07, R15).
- **cut_openings** depends on **wall_solids** (from extrude_walls) and **door_positions** (from resolve_door_positions). Omitting cut_openings prevents walls_with_openings (FP04/R02, R17).
- **resolve_door_positions** must precede cut_openings and publish (FP04/R06, R13, R101). Door_positions is a mandatory prerequisite for openings.
- **weld_endpoints** generates **wall_network**, which is required for build_wall_footprints (FP04/R10). No alternative tools produce wall_network.
- **trace_rooms** produces **room_boundaries**, directly enabling build_floor_slabs (FP04/R11, R16). Room_boundaries must exist before floor_slabs.
- **extrude_walls** creates **wall_solids** needed for resolve_door_positions and cut_openings (FP04/R12, R20). Wall_solids must be present before door positioning.
- **stitch_sheets** and **calibrate_mosaic** are optional unless east/west metric alignment is required (FP04/R01, R03). These are not mandatory for floor_slabs or walls_with_openings.
- **publish** requires all deliverables: floor_slabs, walls_with_openings, and any assembled_plan (FP04/R01, R16). Missing components cause rejection.

## Key Observations
- FP04/R02/R17: Omitted cut_openings caused missing walls_with_openings, confirming its necessity.
- FP04/R07/R15: Missing floor_slabs directly caused publication rejection, validating build_floor_slabs as mandatory.
- FP04/R06/R13: resolve_door_positions is the sole tool for door_positions, required for cut_openings and publish.
- FP04/R10: weld_endpoints is the only tool for wall_network, making it irreplaceable.
- FP04/R16: build_floor_slabs must precede build_wall_footprints, showing independent workflows are possible.

Confidence: 0.95