---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs**: Requires room_boundaries and wall_network. If assembled_plan is in starting_stock, skip calibrate_mosaic.
- **resolve_door_positions**: Requires wall_axes, split_axes, wall_network, and room_boundaries. Mandatory for door_positions, which is required for submission.
- **cut_openings**: Requires wall_solids (from extrude_walls) and wall_axes (from extract_wall_axes). Mandatory for walls_with_openings, which is required for complete_model.
- **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings**: Valid sequence for producing walls_with_openings. Other tools (calibrate_east_sheet, calibrate_west_sheet) are optional.
- **trace_rooms**: Required if room_boundaries are not in starting_stock. Optional if room_boundaries are not needed for deliverable acceptance.
- **publish**: Triggers only when floor_slabs, walls_with_openings, and assembled_plan are confirmed in available_outputs.

## Prerequisites
- **assemble_plan**: If present, skip calibrate_mosaic.
- **room_boundaries**: Required for build_floor_slabs and trace_rooms.
- **wall_network**: Required for build_floor_slabs and resolve_door_positions.
- **door_positions**: Required for submission; only produced by resolve_door_positions.

## Acceptance Requirements
- **complete_model**: Requires floor_slabs (from build_floor_slabs) and walls_with_openings (from cut_openings).
- **walls_with_openings**: Requires cut_openings after extrude_walls and extract_wall_axes.
- **door_positions**: Required for submission; no alternative tools produce this output.

## Terminal Acceptance
- **publish**: Confirmed only when all required artifacts (floor_slabs, walls_with_openings, door_positions, assembled_plan) are in available_outputs.

## Exceptions
- **trace_rooms**: Optional if room_boundaries are not required for deliverable acceptance (e.g., FP11/R10).
- **build_wall_footprints**: Not a valid path to walls_with_openings (FP11/R08).

---
# Key Observations
- FP11/R02: Missing build_floor_slabs causes complete_model failure.
- FP11/R04: Missing cut_openings causes walls_with_openings failure.
- FP11/R06: Missing resolve_door_positions causes door_positions failure.
- FP11/R10: trace_rooms is optional if room_boundaries are not required.
- FP11/R08: build_wall_footprints is not a valid path to walls_with_openings.
