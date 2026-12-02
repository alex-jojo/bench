name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforcement rules
- Follow strict dependency order for processing operations (e.g., calibrate_mosaic before resolve_door_positions)
- Reuse available_outputs to avoid redundant processing
- Use inspect to verify inventory completeness before proceeding
- Avoid unnecessary steps when required outputs are already in starting_stock
- Strict ordering of split_intersections → weld_endpoints → trace_rooms before build_floor_slabs
- Dependency on wall_network and room_boundaries as prerequisites for build_floor_slabs
- Perform 'extrude_walls' before 'cut_openings' to ensure wall solids are available for opening cuts
- Use 'resolve_door_positions' when door openings are scheduled to locate them in model coordinates
- Avoid using calibration tools (east/west_sheet, mosaic) for this deliverable unless explicitly required

## Guardrails
- If 'walls_with_openings' is not in available_outputs and 'cut_openings' is the only tool producing it, the agent must explicitly call 'cut_openings'
- 'build_floor_slabs' must be called when 'floor_slabs' is part of the deliverable's required outputs
- 'resolve_door_positions' must be explicitly called when 'door_positions' is a required output in the submission criteria