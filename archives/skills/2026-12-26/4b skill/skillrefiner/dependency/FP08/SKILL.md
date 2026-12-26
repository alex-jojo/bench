---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If starting_stock includes 'assembled_plan' and 'metric_mosaic', reject 'calibrate_east_sheet', 'calibrate_west_sheet', and 'calibrate_mosaic'.
- 'trace_rooms' must precede 'build_floor_slabs' to generate 'room_boundaries' (required for 'floor_slabs').
- 'split_intersections' and 'weld_endpoints' are required to enable wall network formation (split_axes → wall_network → wall_solids).
- 'extrude_walls' must precede 'resolve_door_positions' to generate 'wall_solids' (required for 'cut_openings').
- 'resolve_door_positions' must precede 'cut_openings' to generate 'door_positions' (required for 'walls_with_openings').
- 'build_floor_slabs' must be explicitly called to generate 'floor_slabs' (required for 'complete_model').
- 'cut_openings' must be applied to 'wall_solids' to produce 'walls_with_openings' (required for 'resolve_door_positions' and 'publish').

## Accepted Outputs
- 'floor_slabs' (from 'build_floor_slabs')
- 'walls_with_openings' (from 'cut_openings')
- 'door_positions' (from 'resolve_door_positions')
- 'assembled_plan' (if in starting_stock)
- 'metric_mosaic' (if in starting_stock)

## Terminal Acceptance
Publish only when all required outputs ('floor_slabs', 'walls_with_openings', 'assembled_plan', 'metric_mosaic') are confirmed in available_outputs.
---
# Key Observations
key_observations: [
  "FP08/R03: 'build_floor_slabs' must be called explicitly to generate 'floor_slabs' (missing in this trace).",
  "FP08/R04: 'cut_openings' must be called on 'wall_solids' to generate 'walls_with_openings' (missing in this trace).",
  "FP08/R10: 'split_intersections' and 'weld_endpoints' are required for wall network formation (not called in this trace).",
  "FP08/R15: 'build_floor_slabs' must be called explicitly to generate 'floor_slabs' (missing in this trace).",
  "FP08/R19: 'cut_openings' must be applied to 'wall_solids' to generate 'walls_with_openings' (successful in this trace)."
]
confidence: 0.95