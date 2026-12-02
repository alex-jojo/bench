workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Wall network formation** (extract_wall_axes → split_intersections → weld_endpoints) is mandatory before resolve_door_positions, extrude_walls, and build_floor_slabs
2. **build_floor_slabs** requires wall_network, wall_footprints, and room_boundaries to be present
3. **cut_openings** requires resolve_door_positions and extrude_walls to be completed
4. **publish** requires floor_slabs, door_positions, and walls_with_openings to be present
5. **resolve_door_positions** requires wall_network as prerequisite
6. **assembled_plan** can replace calibration steps when available
7. **walls_with_openings** requires extrude_walls and resolve_door_positions

### Guardrails
- Prevent publish without floor_slabs
- Prevent publish without door_positions
- Prevent cut_openings without prerequisite outputs
- Validate wall_network formation sequence before using derivatives

### Execution order
1. Extract wall axes
2. Split intersections
3. Weld endpoints
4. Resolve door positions
5. Extrude walls
6. Cut openings
7. Trace rooms
8. Build floor slabs
9. Stitch sheets (if needed)
10. Publish