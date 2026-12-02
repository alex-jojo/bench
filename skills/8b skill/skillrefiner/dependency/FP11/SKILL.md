workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Sequential dependency**: weld_endpoints → trace_rooms → build_floor_slabs (Cluster 0)
2. **Critical path**: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings (Cluster 2)
3. **Coordinate alignment**: assembled_plan and calibrating sheets required for resolve_door_positions (Cluster 1)
4. **Mandatory inspection**: inspect tool required before publish (Cluster 101)
5. **Publish guardrails**: floor_slabs, walls_with_openings, and door_positions must be confirmed in inventory before publish (Clusters 100/102)

### Failure prevention
- Explicit validation of all deliverable prerequisites
- No skipped foundational steps (floor slabs, wall openings, door positions)
- Strict dependency ordering for critical operations