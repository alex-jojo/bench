name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Reinforced Rules
- Use resolve_door_positions only after wall_network, split_axes, and extract_wall_axes are available
- Follow sequence: stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions
- Use build_floor_slabs only after room_boundaries and wall_network are confirmed
- Execute tools in order they appear in validated trace sequences
- Reuse starting_stock outputs like wall_network and split_axes when available
- Avoid redundant tools like stitch_sheets if assembled_plan is present in starting_stock
- Require confirmation of all deliverable-dependent outputs (floor_slabs, door_positions) before publish

### Guardrails
- cut_openings must be executed even if wall_solids is present
- resolve_door_positions requires wall_network, split_axes, and extract_wall_axes
- publish may only be executed when all deliverable-dependent outputs are confirmed