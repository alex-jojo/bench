name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- When 'walls_with_openings' is the target deliverable, the processing sequence must include 'extrude_walls', 'resolve_door_positions', and 'cut_openings' in that order as a mandatory pathway.
- Processing steps must be executed in dependency order (e.g., wall axes → split axes → wall network → room boundaries → floor slabs)
- 'build_floor_slabs' must be explicitly called when 'floor_slabs' is in the work order's required outputs and not already present in the inventory

## Guardrails
- 'build_wall_footprints' requires 'cut_openings' to have been successfully executed prior to its invocation
- If 'door_positions' is in available_outputs, then 'cut_openings' must be executed to generate 'walls_with_openings' before publish
- 'cut_openings' requires 'door_positions' output from 'resolve_door_positions' to locate openings