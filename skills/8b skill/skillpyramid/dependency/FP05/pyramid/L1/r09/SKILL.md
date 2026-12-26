---
name: dependency-fp05-r09
description: |
  Provisional Skill: Floor-Plan Completion Sequence with Wall Network Construction
---

### Provisional Skill: Floor-Plan Completion Sequence with Wall Network Construction  
**Purpose**  
Complete a floor-plan workflow by constructing a wall network, extruding walls, resolving door positions, tracing rooms, and building floor slabs in a structured sequence.  

**When to Use**  
This skill is required when the inventory lacks a `wall_network` and the workflow depends on resolving wall geometry for subsequent operations like door positioning or floor slab construction.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `split_axes` (from split intersections)  

**Workflow**  
1. [reuse skill: construct-wall-network | when: wall_network is missing | provides: wall_network]  
2. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` (required for `cut_openings`).  
3. **Resolve Door Positions**: Execute `resolve_door_positions` to determine opening placements.  
4. **Cut Openings**: Apply `cut_openings` to `wall_solids` using resolved door positions.  
5. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
6. **Build Floor Slabs**: Execute `build_floor_slabs` using room boundaries.  
7. **Publish**: Export the completed floor-plan deliverable after all components are ready.  

**Verification**  
Confirm the presence of `wall_network`, `wall_solids`, `walls_with_openings`, `room_boundaries`, and `floor_slabs` in the inventory before publication.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if any intermediate output (`wall_axes`, `split_axes`) is missing.  

**Output**  
- `walls_with_openings`: Walls with resolved door positions.  
- `floor_slabs`: Constructed floor slabs aligned with room boundaries.  
- `room_boundaries`: Defined room boundaries for spatial organization.
