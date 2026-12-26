---
name: dependency-fp03-r09
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Extrude Walls First**: `extrude_walls` must precede operations requiring wall solids (e.g., `cut_openings`). Observed in trajectory R09, where `extrude_walls` generated `wall_solids` (needed for later door-cutting).  
2. **Room Boundaries Dependency**: [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries] must occur before `build_floor_slabs` to define room boundaries for slab creation. Trajectory R09 confirmed this sequence: [reuse skill: trace-rooms-for-room-boundaries] → `build_floor_slabs`.  
3. **Door Positioning Precedence**: `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates. Trajectory R09 executed this order, enabling `cut_openings` to produce `walls_with_openings`.  

**Applicability**  
- **Required for `complete_model`**: All steps (`extrude_walls`, [reuse skill: trace-rooms-for-room-boundaries], `build_floor_slabs`, `resolve_door_positions`, `cut_openings`) are necessary to fulfill the deliverable.  
- **Inventory Check**: If `wall_solids`, `room_boundaries`, `door_positions`, and `walls_with_openings` are confirmed in inventory, `publish` is valid.  

**Unresolved Cases**  
- **Alternative Sequences**: Could `trace_rooms` be deferred until after `extrude_walls`? Uncertain; trajectory R09 used [reuse skill: trace-rooms-for-room-boundaries] before `extrude_walls`, but dependencies may vary.  
- **Unused Tools**: Tools like `weld_endpoints` or `split_intersections` were not required here (starting_stock already included `wall_network` and `split_axes`).  

**Evidence**  
- Trajectory R09 confirmed the sequence:  
  `extrude_walls` → [reuse skill: trace-rooms-for-room-boundaries] → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
- Observations ruled out reusing `stitch_sheets` or recalibrating fragments (starting_stock already included `assembled_plan`, `east_metric`, `west_metric`).  

**Note**: A single trajectory cannot confirm universal rules. Reordering steps (e.g., [reuse skill: trace-rooms-for-room-boundaries] after `extrude_walls`) may be valid in other contexts.
