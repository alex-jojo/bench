name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Following validated operation order based on output dependencies
- Reusing available starting_stock outputs when applicable
- Using inspection to confirm inventory state before publication
- 'build_floor_slabs' may only be called when 'wall_network' and 'room_boundaries' are confirmed in inventory
- 'resolve_door_positions' must be called when 'wall_axes' and 'split_axes' are present
- 'resolve_door_positions' must precede 'cut_openings'
- 'cut_openings' requires 'resolve_door_positions' to have been executed
- 'extrude_walls' must be executed before 'stitch_sheets' when 'assembled_plan' is required
- 'cut_openings' must be executed before publication if 'walls_with_openings' is required
- All tools producing outputs explicitly listed as required for submission must be explicitly executed

## Guardrails
- Do not assume outputs can be inferred without executing required tools
- Do not omit essential tools when their outputs are not initially present in inventory