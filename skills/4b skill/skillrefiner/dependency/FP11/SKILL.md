name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced rules
- Always verify inventory state using 'inspect' before executing new processing steps
- Follow validated sequence: split_intersections → weld_endpoints → trace_rooms → build_floor_slabs
- Use existing calibrated metrics (east_metric/west_metric) from starting_stock when available
- Confirm all required artifacts are in confirmed inventory before publishing
- Apply tools in exact sequence: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
- 'cut_openings' is the definitive tool for producing 'walls_with_openings'
- 'publish' requires confirmation of all explicitly listed outputs (e.g., 'complete_model' requires 'floor_slabs', 'door_positions', etc.)

## Guardrails
- If 'wall_solids' is present and 'walls_with_openings' is required, execute 'cut_openings'
- 'resolve_door_positions' requires successful completion of 'extract_wall_axes', 'split_intersections', 'weld_endpoints', and 'trace_rooms'
- 'build_floor_slabs' may only be called after 'weld_endpoints' and 'trace_rooms' have completed successfully