name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.


# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Enforced Workflow Sequence
1. build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs
2. calibrate_east_sheet → calibrate_west_sheet → stitch_sheets
3. extract_wall_axes → split_intersections → weld_endpoints → extrude_walls

### Guardrails
- resolve_door_positions may only be called when wall_network or split_axes are present in available_outputs and door_positions is not already confirmed
- build_floor_slabs can only be called when both wall_network and room_boundaries are present in the inventory
- cut_openings must be called when walls_with_openings is a required output and wall_solids, door_positions, and wall_network are confirmed
- if wall_network or split_axes are present, resolve_door_positions must be called before publication
- build_floor_slabs must be explicitly called when floor_slabs is a required output for the deliverable
- stitch_sheets may only be used when both east_metric and west_metric are confirmed in available_outputs