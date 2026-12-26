workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Strict sequential execution**: resolve_door_positions → cut_openings → walls_with_openings (validated by Cluster 0 and Cluster 101)
2. **Wall network foundation**: weld_endpoints and split_intersections must complete before door position resolution (Cluster 0 reinforcement)
3. **Floor slab dependency**: build_floor_slabs is mandatory for publication, requiring prior room_boundaries from trace_rooms (Cluster 1 and Cluster 100)
4. **Inventory validation**: publication requires floor_slabs, walls_with_openings, and room_boundaries to be explicitly generated (Clusters 100-102)
5. **Critical path**: trace_rooms → extract_wall_axes → split_intersections → weld_endpoints → extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs (Cluster 2 synthesis)

### Guardrails
- **Pre-publication checks**: Verify floor_slabs, walls_with_openings, and room_boundaries exist in inventory
- **Conditional execution**: cut_openings requires door_positions and wall_solids; resolve_door_positions requires wall_network
- **Mandatory steps**: build_floor_slabs must be called if floor_slabs are needed for deliverables

### Failure prevention
- Explicitly call resolve_door_positions when wall_solids or wall_network are present
- Ensure cut_openings is executed whenever walls_with_openings are required
- Never assume missing outputs can be derived from indirect dependencies