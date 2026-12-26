workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Validated Behaviors
1. **Structural precedence**: 'weld_endpoints' → 'trace_rooms' → 'build_floor_slabs' (Cluster 0)
2. **Door resolution prerequisites**: 'wall_network' and 'room_boundaries' required for 'resolve_door_positions' (Cluster 1)
3. **Opening workflow**: 'extrude_walls' → 'resolve_door_positions' → 'cut_openings' (Cluster 2)
4. **Publish validation**: Requires 'floor_slabs', 'wall_solids', and 'metric_mosaic' (Cluster 100)
5. **Cut_openings dependency**: Requires 'wall_solids' and 'door_positions' (Cluster 2)

### Guardrails
- Prevent 'resolve_door_positions' unless 'walls_with_openings' exists (Cluster 102)
- Enforce 'extrude_walls' before 'resolve_door_positions' (Cluster 101)

### Key Constraints
- 'cut_openings' must execute after 'extrude_walls' and 'resolve_door_positions'
- 'publish' requires explicit confirmation of all structural and metric artifacts
- 'resolve_door_positions' cannot execute without 'walls_with_openings' in inventory