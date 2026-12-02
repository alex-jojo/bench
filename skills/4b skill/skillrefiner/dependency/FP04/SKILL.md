name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced dependencies
- 'cut_openings' must be called only after 'resolve_door_positions' has been executed and 'door_positions' is in the inventory
- 'build_floor_slabs' requires 'room_boundaries' and 'wall_network' as inputs
- 'extrude_walls' must be completed before 'trace_rooms', which must be completed before 'resolve_door_positions', which must be completed before 'cut_openings'
- 'weld_endpoints' → 'build_wall_footprints' → 'extrude_walls' → 'trace_rooms' → 'build_floor_slabs' → 'resolve_door_positions' → 'cut_openings' → 'publish'

## Guardrails
- If 'walls_with_openings' is required, explicitly call 'cut_openings'
- If both 'east_metric' and 'west_metric' are present, explicitly call 'stitch_sheets' before publish
- If 'door_positions' is required, explicitly call 'resolve_door_positions' before publish
- If 'floor_slabs' is required, explicitly call 'build_floor_slabs' before publish