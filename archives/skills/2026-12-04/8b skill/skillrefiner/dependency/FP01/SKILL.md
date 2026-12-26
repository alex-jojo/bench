workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Structural-first sequencing**: Execute `extrude_walls` before `resolve_door_positions` and `trace_rooms`; complete `build_floor_slabs` last
2. **Wall network prerequisites**: `resolve_door_positions` requires `split_axes` → `weld_endpoints` → `wall_network` inventory
3. **Room boundary dependency**: `build_floor_slabs` mandates `trace_rooms` → `room_boundaries` inventory
4. **Opening creation protocol**: When `door_positions` and `wall_solids` coexist in inventory, execute `cut_openings` to produce `walls_with_openings`
5. **Submission guardrails**: Final `publish` action only permitted when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are simultaneously confirmed

### Failure prevention
- Explicitly validate `floor_slabs` presence before submission
- Require `door_positions` inventory verification before publication
- Enforce `cut_openings` execution when door positioning artifacts exist

### Execution flow
1. Axis processing (split_intersections → weld_endpoints)
2. Wall network creation (wall_network)
3. Door position resolution (resolve_door_positions)
4. Opening creation (cut_openings → walls_with_openings)
5. Room boundary tracing (trace_rooms → room_boundaries)
6. Floor slab construction (build_floor_slabs)
7. Final publication (publish)