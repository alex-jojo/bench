---
name: dependency-fp05-r16
description: |
  Sequential Processing for Complete Model Assembly with Wall Network Reuse
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Purpose**  
Assemble a complete architectural model by sequentially processing wall construction, room tracing, and floor slab creation, with optimized wall network resolution via reusable components.  

**When to Use**  
This skill is required when the inventory lacks a `wall_network` and the workflow depends on resolving wall geometry for subsequent operations like door positioning or floor slab construction.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `split_axes` (from split intersections)  

**Workflow**  
1. **Build Wall Footprints**: Execute `build_wall_footprints` to establish foundational wall outlines.  
2. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids.  
3. **Construct Wall Network**:  
   ```text
   [reuse skill: construct-wall-network | when: wall_network needed | provides: wall_network]
   ```  
   Resolve wall geometry by extracting axes, splitting intersections, and welding endpoints.  
4. **Resolve Door Positions**: Apply `resolve_door_positions` to determine opening placements.  
5. **Cut Openings**: Execute `cut_openings` to create openings in wall solids.  
6. **Trace Rooms**: Use `trace_rooms` to identify room boundaries.  
7. **Build Floor Slabs**: Generate `floor_slabs` aligned with room boundaries.  
8. **Publish Model**: Finalize with `publish` to export the complete model.  

**Verification**  
Confirm the presence of `wall_network`, `walls_with_openings`, `room_boundaries`, and `floor_slabs` in the inventory after execution. This output is critical for downstream operations.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if any intermediate output (`wall_axes`, `split_axes`) is missing.  

**Output**  
- `complete_model`: A finalized architectural model with resolved walls, openings, rooms, and floor slabs.
