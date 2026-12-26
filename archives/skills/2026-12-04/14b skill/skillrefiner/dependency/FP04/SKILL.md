## Workflow dependency skill

### Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Rules
1. **Explicit Dependency Chains**
   - `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) as prerequisites, enforcing the sequence: `extrude_walls → resolve_door_positions → cut_openings`.
   - `build_floor_slabs` requires `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) to be explicitly present in inventory.
   - `resolve_door_positions` depends on completed `wall_network` and `room_boundaries`.

2. **Mandatory Workflow Sequence**
   - `build_wall_footprints → extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings` must execute in this order with dependency checks.

3. **Publication Requirements**
   - `publish` may only occur after `walls_with_openings` and `floor_slabs` are confirmed in inventory.

4. **Guardrails**
   - The `complete_model` deliverable requires explicit execution of `build_floor_slabs` after `trace_rooms`—floor_slabs cannot be inferred from other outputs.