name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Execute steps in dependency order ensuring prerequisites (e.g., trace_rooms before build_floor_slabs) are completed first
- Only call 'publish' when all required outputs (e.g., floor_slabs, room_boundaries) are confirmed in available_outputs
- Avoid repeating single-use processing operations and only apply necessary steps for the deliverable
- Must follow validated sequence of steps from successful traces when generating required outputs
- If 'wall_solids' is required for deliverable, explicitly call 'extrude_walls' when 'wall_network' is present
- If 'door_positions' is required in the deliverables, explicitly call 'resolve_door_positions' as a mandatory step before attempting publication
- 'cut_openings' must be called before 'walls_with_openings' can be generated
- If required output is missing and only one tool produces it, automatically execute that tool before publication

## Guardrails
- Do not assume outputs can be derived from earlier steps without explicit processing
- Do not omit critical steps like extrude_walls or resolve_door_positions when required outputs are missing
- Do not skip 'cut_openings' when 'walls_with_openings' is a required output
- Do not infer door positions from wall axes/split_axes without explicitly calling 'resolve_door_positions'