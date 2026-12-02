---
name: dependency-fp01-r15
description: |
  Provisional Skill: **Construct Floor Slabs After Wall Solids**
---

### Provisional Skill: **Construct Floor Slabs After Wall Solids**

**Supported Rule**:  
To deliver `floor_slabs` for enclosed rooms, the `build_floor_slabs` tool must be executed **after** generating `wall_solids` (via `extrude_walls`) and resolving door positions (`resolve_door_positions`). This ensures wall geometry and openings are finalized before slab creation.

**Applicability**:  
- **Required Inputs**: `wall_solids` (from `extrude_walls`), `door_positions` (from `resolve_door_positions`), and `room_boundaries` (implied by `trace_rooms` in starting_stock).  
- **Ordering**: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `build_floor_slabs` → `publish`.  

**Observations from R15**:  
- The trajectory failed at `publish` because `floor_slabs` were never generated.  
- `build_floor_slabs` was not called, despite `wall_solids` and `door_positions` being available.  

**Untested Possibility**:  
Whether `build_floor_slabs` requires `room_boundaries` (not explicitly in starting_stock) remains unresolved.  

**Evidence-Ruled-Out Cases**:  
- `floor_slabs` cannot be generated without explicitly calling `build_floor_slabs`.  
- Reusing incomplete wall data (e.g., `wall_footprints` instead of `wall_solids`) fails to meet slab construction prerequisites.  

**Alternative Explanations**:  
If `room_boundaries` were missing, `trace_rooms` might need prior execution. However, starting_stock implied its availability.
