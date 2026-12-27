---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If starting_stock lacks 'assembled_plan', execute 'stitch_sheets' to generate it.
- 'extract_wall_axes' requires 'assembled_plan' and 'wall_axes' from 'split_intersections' and 'weld_endpoints'.
- 'resolve_door_positions' depends on 'extract_wall_axes', 'split_axes', and 'wall_network' (from 'split_intersections' and 'weld_endpoints').
- 'cut_openings' is mandatory to produce 'walls_with_openings', which is required for 'complete_model' acceptance.
- 'build_floor_slabs' is required to generate 'floor_slabs', a component of 'complete_model'.
- 'calibrate_mosaic' is only needed if 'assembled_plan' is not in starting_stock and 'east_metric'/'west_metric' are present.
- 'publish' is allowed only when 'floor_slabs', 'wall_solids', 'walls_with_openings', and 'door_positions' are confirmed in available_outputs.

## Prerequisites
- 'stitch_sheets' must precede 'extract_wall_axes' when 'assembled_plan' is not available.
- 'split_intersections' must occur before 'weld_endpoints' to form 'wall_network'.
- 'resolve_door_positions' must follow 'extract_wall_axes', 'split_intersections', and 'weld_endpoints'.
- 'cut_openings' must be executed after 'extrude_walls' and 'resolve_door_positions'.
- 'build_floor_slabs' must be executed before 'trace_rooms' if 'room_boundaries' are needed.

## Acceptance Requirements
- 'complete_model' requires 'floor_slabs', 'wall_solids', 'walls_with_openings', and 'door_positions' in confirmed inventory.
- 'walls_with_openings' is exclusively produced by 'cut_openings' and cannot be bypassed.
- 'door_positions' is exclusively produced by 'resolve_door_positions' and cannot be bypassed.

## Terminal Acceptance
- 'publish' is valid only when all required outputs for 'complete_model' are confirmed in available_outputs.

## Key Observations
- FP09/R04: Missing 'cut_openings' led to absence of 'walls_with_openings' despite 'assembled_plan' in starting_stock.
- FP09/R07: Skipping 'resolve_door_positions' caused 'door_positions' to be missing, leading to publication rejection.
- FP09/R13: 'build_floor_slabs' was skipped, resulting in absence of 'floor_slabs' despite 'assembled_plan' in starting_stock.
- FP09/R15: 'resolve_door_positions' was not executed, causing 'door_positions' to be missing.
- FP09/R19: All required tools for 'complete_model' were skipped, leading to publication rejection.

## Conflicts Resolved
- 'stitch_sheets' is mandatory when 'assembled_plan' is not in starting_stock, even if 'east_metric' and 'west_metric' are present.
- 'build_floor_slabs' is required for 'floor_slabs' even if 'assembled_plan' is available in starting_stock.
- 'cut_openings' is the sole producer of 'walls_with_openings', making it non-negotiable for 'complete_model' acceptance.