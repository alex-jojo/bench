---
name: dependency-fp05-r12
description: |
  Sequential Processing for Floor Slabs with Wall Network Reuse
---

### Provisional Skill: Sequential Processing for Floor Slabs with Wall Network Reuse  
**Supported Rules**:  
1. **Dependency Chain**: `construct-wall-network → build_wall_footprints → trace_rooms → build_floor_slabs` generates `floor_slabs` for enclosed rooms.  
2. **Calibration Prerequisite**: `assembled_plan`, `east_metric`, and `west_metric` (from starting_stock) must be available to validate spatial alignment before `trace_rooms` and `build_floor_slabs`.  
3. **Single-Use Constraints**: Tools like `split_intersections` and `weld_endpoints` are consumed via `construct-wall-network` and cannot be reused.  

**Workflow**  
1. **Construct Wall Network**:  
   [reuse skill: construct-wall-network | when: wall_network missing | provides: wall_network]  
   - Uses `assembled_plan` to generate `wall_network` via `split_intersections → weld_endpoints`.  
2. **Build Wall Footprints**:  
   - Executes `build_wall_footprints` using `wall_network` and `assembled_plan` to create structural base.  
3. **Trace Rooms**:  
   - Runs `trace_rooms` on `wall_network` and `wall_footprints` to define room boundaries.  
4. **Build Floor Slabs**:  
   - Invokes `build_floor_slabs` with `room_boundaries` and `wall_footprints` to construct slabs.  

**Verification**  
Confirm `floor_slabs` is present after `build_floor_slabs` completes.  
Ensure `wall_network` is consumed by `build_wall_footprints` and not reused.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Fails if `construct-wall-network` outputs (`wall_network`) are missing.  
- Cannot rerun `split_intersections` or `weld_endpoints` after reusing `construct-wall-network`.  

**Output**  
- `floor_slabs`: Final floor slabs for enclosed rooms, dependent on resolved wall network and room boundaries.
