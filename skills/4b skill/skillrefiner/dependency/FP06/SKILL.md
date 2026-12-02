name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Codified patterns
- Execute [weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish] in sequence
- 'cut_openings' requires extrude_walls, resolve_door_positions, and split_intersections to complete successfully
- 'trace_rooms' requires 'walls_with_openings' to be present in available_outputs
- 'build_floor_slabs' requires weld_endpoints, build_wall_footprints, and trace_rooms to complete
- 'resolve_door_positions' is mandatory if 'door_positions' is required for submission
- 'build_floor_slabs' is the only tool that produces 'floor_slabs'

## Guardrails
- Explicitly verify all deliverable components in available_outputs before publication
- Do not assume completeness based on intermediate outputs without final step execution