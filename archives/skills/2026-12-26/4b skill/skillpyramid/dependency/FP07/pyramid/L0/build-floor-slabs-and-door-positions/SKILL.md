---
name: build-floor-slabs-and-door-positions
description: |
  Integrates floor slab generation and door position resolution through sequential wall network, room boundary, and opening processing.
---

# Build Floor Slabs and Door Positions  

## Purpose  
Coordinates architectural modeling workflows to generate floor slabs and door positions by resolving wall axes, room boundaries, and wall networks.  

## When to Use  
When wall axes, room boundaries, and wall networks are resolved, and floor slab/door position generation is required for a floor-plan deliverable.  

## Inputs / Expected Context  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  
- `wall_network` (from `weld_endpoints`)  
- `wall_solids` (from `extrude_walls`)  

## Workflow  
1. **Resolve Wall Network**: Use `weld_endpoints` to join wall axes into a coherent network.  
2. **Trace Rooms**: Apply `trace_rooms` to extract room boundaries from the wall network.  
3. **Resolve Door Positions**: Call `resolve_door_positions` to locate doors using wall axes and network.  
4. **Extrude Walls**: Generate full-height wall solids via `extrude_walls`.  
5. **Cut Openings**: Use `cut_openings` to create door openings in wall solids.  
6. **Build Floor Slabs**: Execute `build_floor_slabs` with room boundaries and wall network.  
7. **Publish**: Confirm all outputs (`floor_slabs`, `walls_with_openings`) are in inventory.  

## Verification  
- `floor_slabs` and `walls_with_openings` must be confirmed in available_outputs.  
- `publish` must be triggered only after all required artifacts are validated.  

## Constraints / Guardrails  
- Single-use processing: Once `floor_slabs` or `walls_with_openings` are produced, they cannot be reprocessed.  
- Dependencies: All prior steps (wall network, room boundaries) must complete successfully.  
- No alternative paths: Skipping `trace_rooms` or `weld_endpoints` invalidates the workflow.  

## Output  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (from `cut_openings`)  

```text
[reuse skill: trace_rooms | when: wall_network available | provides: room_boundaries]  
[reuse skill: weld_endpoints | when: wall_axes available | provides: wall_network]  
[reuse skill: resolve_door_positions | when: split_axes and wall_network available | provides: door_positions]  
[reuse skill: extrude_walls | when: wall_axes available | provides: wall_solids]  
[reuse skill: cut_openings | when: door_positions and wall_solids available | provides: walls_with_openings]  
[reuse skill: build_floor_slabs | when: room_boundaries and wall_network available | provides: floor_slabs]
