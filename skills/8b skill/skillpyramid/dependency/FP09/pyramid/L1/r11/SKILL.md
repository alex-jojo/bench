---
name: dependency-fp09-r11
description: |
  Trace rooms and build floor slabs using shared wall processing
---

### Skill: Room Boundary and Floor Slab Workflow  
**Purpose**  
Generate `room_boundaries` and `floor_slabs` by processing wall networks and tracing enclosed spaces.  

**When to Use**  
- Required when `floor_slabs` are the target deliverable and `room_boundaries` are not pre-existing.  
- Valid when fragmented plans (`east_metric`, `west_metric`) require alignment and structural analysis before room tracing.  

**Inputs / Expected Context**  
- `east_metric` and `west_metric` for plan alignment  
- Available work units for five processing steps (stitching, axis extraction, splitting, welding, tracing, and slab construction)  

**Workflow**  
1. **Stitch Sheets**: Use `stitch_sheets` to register `east_metric` and `west_metric` into an `assembled_plan`.  
2. **Extract Wall Axes**: Apply `extract_wall_axes` to derive wall axes from the assembled plan.  
3. **Split Intersections**: Execute `split_intersections` to break axes at crossings, producing `split_axes`.  
4. **Weld Endpoints**: Use `weld_endpoints` to join coincident endpoints, forming a coherent `wall_network`.  
5. **[reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]**  
6. **Trace Rooms**: Call `trace_rooms` on the wall network to identify `room_boundaries`.  
7. **Build Floor Slabs**: Use `build_floor_slabs` on room boundaries to generate `floor_slabs`.  

**Verification**  
- Confirm `room_boundaries` and `floor_slabs` appear in `available_outputs` after all steps.  
- Ensure no missing prerequisites (e.g., `wall_network` before `trace_rooms`).  

**Constraints / Guardrails**  
- Requires `east_metric` and `west_metric` as starting stock for plan alignment.  
- Cannot reuse `floor_slabs` if already produced in the inventory.  
- Work units must cover five processing steps (alignment, axis processing, tracing, and slab construction).  

**Output**  
- `floor_slabs` as the final deliverable for publication.
