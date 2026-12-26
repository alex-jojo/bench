name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- 'resolve_door_positions' must be called only after 'extract_wall_axes' and 'split_intersections' have been successfully completed
- 'trace_rooms' must be executed before 'build_floor_slabs' to ensure 'room_boundaries' is available
- The sequence [extract_wall_axes, split_intersections, weld_endpoints, build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings] is required to produce 'walls_with_openings'

## Guardrails
- 'build_floor_slabs' must be called before 'publish' if 'complete_model' is the deliverable
- 'cut_openings' must be called when 'resolve_door_positions' is executed, as 'walls_with_openings' is a prerequisite for door placement validation
- 'resolve_door_positions' must be called when 'door_positions' is needed for submission unless explicitly derived from starting_stock
- 'cut_openings' must be called when 'wall_solids' and 'door_positions' are both in available_outputs