workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
# Workflow dependency skill

## Core dependency rules
1. **build_floor_slabs** requires trace_rooms (to create room_boundaries) and weld_endpoints (to create wall_network) as direct prerequisites
2. **resolve_door_positions** must be executed after weld_endpoints and split_intersections, and before cut_openings
3. **cut_openings** requires extrude_walls as immediate predecessor
4. **publish** is contingent on all structural elements (floor_slabs, wall_solids, walls_with_openings) being complete
5. **build_floor_slabs** must be executed before publication if floor_slabs are listed in starting_stock or required_outputs
6. **extrude_walls** and **cut_openings** must be executed before any steps dependent on wall openings or door positions

## Guardrails
- Never assume floor slabs can be derived from wall_solids without explicit build_floor_slabs execution
- Always validate wall_network existence before door position resolution
- Ensure all required_outputs are present in confirmed inventory before submission

```