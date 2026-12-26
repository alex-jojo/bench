---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **build_floor_slabs** requires **room_boundaries** (from trace_rooms) and **wall_network** (from weld_endpoints) as prerequisites. If metric_mosaic is in starting_stock, skip calibration tools.
- **extrude_walls** requires **wall_solids** (from build_wall_footprints or wall_network) as input. Always execute before cut_openings.
- **cut_openings** requires **wall_solids** (from extrude_walls) and **door_positions** (from resolve_door_positions). Resolve_door_positions needs **wall_network** (from weld_endpoints) and **metric_mosaic** (from calibrate_mosaic or starting_stock).
- **resolve_door_positions** is mandatory if door_positions are not in starting_stock. It depends on **split_axes** (from split_intersections) and **wall_axes** (from extract_wall_axes).
- **stitch_sheets** and calibration tools (calibrate_east_sheet, calibrate_west_sheet) are only required if metric_mosaic is not in starting_stock.
- **walls_with_openings** is a terminal deliverable requiring cut_openings. Publication fails if this output or build_floor_slabs is missing.
- **inspect** must verify all prerequisites before executing critical steps like cut_openings or publish.
- **publish** is terminal and requires: floor_slabs (from build_floor_slabs), walls_with_openings (from cut_openings), and room_boundaries (from trace_rooms) for complete_model. If metric_mosaic is in starting_stock, skip calibration steps.

## Prerequisites
- **build_floor_slabs**: room_boundaries, wall_network
- **cut_openings**: wall_solids, door_positions
- **resolve_door_positions**: wall_network, metric_mosaic, split_axes, wall_axes
- **walls_with_openings**: depends on cut_openings
- **complete_model**: floor_slabs, walls_with_openings, room_boundaries

## Terminal Acceptance
- **publish** succeeds only if: floor_slabs, walls_with_openings, and room_boundaries are in available_outputs. Calibration tools are optional if metric_mosaic is present in starting_stock.
- **publication_rejected** occurs if: walls_with_openings is missing (due to unexecuted cut_openings), floor_slabs is absent, or door_positions is missing (due to unexecuted resolve_door_positions).

## Conflicts
- **split_intersections** is not mandatory for build_floor_slabs (FP10/R11 bypasses it). However, resolve_door_positions requires split_axes (from split_intersections) as input.
- **build_wall_footprints** is irrelevant for walls_with_openings (FP10/R02/R08). cut_openings is mandatory for walls_with_openings.

## Supported Exceptions
- If metric_mosaic is in starting_stock, skip calibrate_east_sheet, calibrate_west_sheet, and stitch_sheets.
- If door_positions are in starting_stock, skip resolve_door_positions.

## Fallback
- If any prerequisite is missing, the order fails. For example, omitting weld_endpoints prevents resolve_door_positions, leading to missing door_positions and publication rejection.

