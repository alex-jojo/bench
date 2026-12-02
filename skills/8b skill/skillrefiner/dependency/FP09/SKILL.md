workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
# Workflow dependency skill

## Core dependencies
1. **Wall network foundation**: split_intersections → weld_endpoints → extract_wall_axes must execute in sequence before any door/room/floor processing
2. **Structural alignment**: stitch_sheets (assembled_plan) and calibrate_east_sheet/west_metric are required before resolving door positions
3. **Door processing chain**: resolve_door_positions requires wall_network and must precede cut_openings
4. **Room/floor dependency**: trace_rooms requires weld_endpoints/wall_network; build_floor_slabs requires trace_rooms
5. **Critical guardrails**: publish only if floor_slabs exists; cut_openings requires extrude_walls and resolve_door_positions

## Failure prevention
- Never omit extrude_walls before cut_openings
- Always execute resolve_door_positions when door_positions is a deliverable prerequisite
- Verify floor_slabs existence before publication

## Execution order
1. Calibrate fragments (calibrate_east_sheet, calibrate_west_sheet)
2. Assemble sheets (stitch_sheets)
3. Create wall network (split_intersections → weld_endpoints → extract_wall_axes)
4. Resolve door positions (resolve_door_positions)
5. Trace rooms (trace_rooms)
6. Build floor slabs (build_floor_slabs)
7. Extrude walls (extrude_walls)
8. Cut openings (cut_openings)
9. Publish final deliverable
```