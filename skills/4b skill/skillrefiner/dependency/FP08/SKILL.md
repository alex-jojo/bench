name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
1. Execute 'cut_openings' only after 'resolve_door_positions' and 'extrude_walls' have been completed, with 'door_positions' present in available_outputs
2. Enforce sequence: extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs → publish
3. Follow dependency order: trace_rooms → build_floor_slabs → extrude_walls → resolve_door_positions → cut_openings → publish
4. Explicitly execute all processing steps required for final deliverable, even if outputs are present in starting_stock
5. If 'wall_solids' is present, 'cut_openings' must be executed before steps requiring 'walls_with_openings' as input

## Guardrails
- Do not assume starting_stock outputs are sufficient without executing required processing steps
- Do not prioritize tool execution based on output presence alone
- Always perform calibration steps (e.g., calibrate_mosaic) for final assembly