---
name: dependency-fp03-r12
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rules**  
When tasked with delivering floor slabs for enclosed rooms (target: `floor_slabs`), the following sequence is supported by observations from trajectory **R12**:  
1. **Process wall axes**: Use `split_intersections` (produces `split_axes`) and `weld_endpoints` (produces `wall_network`) to refine wall geometry from initial `wall_axes`.  
2. **Identify rooms**: [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]  
3. **Generate floor slabs**: Execute `build_floor_slabs` once `room_boundaries` are available.  
4. **Publish**: Submit via `publish` only when `floor_slabs` is confirmed in inventory.  

**Applicability**  
This workflow applies when starting with `wall_axes` and requiring `floor_slabs`, as in trajectory R12. The sequence ensures dependencies (e.g., `wall_network` for room boundary generation) are met before final output.  

**Unresolved Cases**  
- **Untested possibilities**: Could `split_intersections` and `weld_endpoints` be reordered? Could `trace_rooms` bypass `wall_network` if `room_boundaries` already exist?  
- **Evidence rules out**: No alternative path to `floor_slabs` is confirmed here. For example, skipping `split_intersections` or `weld_endpoints` would leave `wall_network` incomplete, blocking room boundary generation.  

**Notes**  
This skill is provisional; a single trajectory cannot confirm universal rules. Alternative workflows (e.g., using `stitch_sheets` or `calibrate_mosaic`) are untested in this context.
