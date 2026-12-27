---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If starting_stock contains 'assembled_plan', skip 'stitch_sheets'.
- If starting_stock contains 'wall_footprints', skip 'build_wall_footprints'.
- If starting_stock contains 'east_metric' and 'west_metric', skip 'calibrate_east_sheet' and 'calibrate_west_sheet'.
- 'resolve_door_positions' must be called after 'weld_endpoints' and 'extract_wall_axes' produce 'wall_network' and 'wall_axes'.
- 'cut_openings' is required to generate 'walls_with_openings', which is necessary for 'complete_model'.
- 'build_floor_slabs' requires 'wall_network', 'build_wall_footprints', and 'trace_rooms' to be confirmed in inventory.
- 'trace_rooms' depends on 'wall_axes' and 'split_axes' from 'split_intersections' and 'weld_endpoints'.
- 'publish' is only allowed when all required outputs ('floor_slabs', 'walls_with_openings', 'door_positions') are confirmed in inventory.

## Prerequisites
- 'weld_endpoints' must be called before 'resolve_door_positions'.
- 'extract_wall_axes' must be called before 'resolve_door_positions'.
- 'split_intersections' must be called before 'weld_endpoints'.
- 'trace_rooms' must be called before 'build_floor_slabs'.
- 'extrude_walls' must be called before 'cut_openings'.

## Acceptance Requirements
- 'floor_slabs' must be present for 'build_floor_slabs' acceptance.
- 'walls_with_openings' must be present for 'complete_model' acceptance.
- 'door_positions' must be present for 'resolve_door_positions' acceptance.

## Key Observations
- FP05/R03: Missing 'cut_openings' led to rejection despite 'wall_solids'.
- FP05/R07: Missing 'build_floor_slabs' led to rejection despite 'assembled_plan' and 'wall_axes'.
- FP05/R17: Missing 'cut_openings' and 'resolve_door_positions' led to rejection.
- FP05/R20: 'east_metric' and 'west_metric' allowed skipping calibration steps.

## Conflicts Resolved
- FP05/R10: 'trace_rooms' failure resolved by ensuring 'split_axes' and 'wall_axes' are present.
- FP05/R15: 'door_positions' missing resolved by requiring 'resolve_door_positions' after 'weld_endpoints' and 'extract_wall_axes'.

## Confirmed Path
1. split_intersections → 2. weld_endpoints → 3. extract_wall_axes → 4. build_wall_footprints → 5. extrude_walls → 6. resolve_door_positions → 7. cut_openings → 8. trace_rooms → 9. build_floor_slabs → 10. publish