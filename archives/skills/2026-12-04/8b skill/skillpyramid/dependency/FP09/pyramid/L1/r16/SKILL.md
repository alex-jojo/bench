---
name: dependency-fp09-r16
description: |
  Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Purpose**  
Produce a complete architectural model by sequentially processing wall networks, door positions, room boundaries, and floor slabs.  

**When to Use**  
- Required when assembling a complete model from fragmented drawings.  
- Valid when starting stock includes `assembled_plan`, `split_axes`, and calibrated sheets (`east_metric`, `west_metric`).  

**Inputs / Expected Context**  
- `assembled_plan` (from `stitch_sheets`)  
- `split_axes` (from `split_intersections`)  
- `wall_network` (from `weld_endpoints`)  
- `door_positions` (from `resolve_door_positions`)  
- Available work units for multiple processing steps.  

**Workflow**  
1. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to create `wall_network`.  
2. **[Reuse Skill]**: [reuse skill: wall-openings-workflow | when: extrude_walls and resolve_door_positions | provides: walls_with_openings]  
3. **Trace Rooms**: Apply `trace_rooms` to define `room_boundaries`.  
4. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  
5. **Publish**: Finalize with `publish` when all components (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) are available.  

**Verification**  
- Confirm `walls_with_openings` and `floor_slabs` appear in `available_outputs` after workflow completion.  
- Ensure no missing prerequisites (e.g., `wall_network` before door positioning).  

**Constraints / Guardrails**  
- Requires `assembled_plan` and `split_axes` as foundational inputs.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover welding, door positioning, and slab construction steps.  

**Output**  
- Complete architectural model with `floor_slabs`, `wall_solids`, `walls_with_openings`, and `room_boundaries` for publication.
