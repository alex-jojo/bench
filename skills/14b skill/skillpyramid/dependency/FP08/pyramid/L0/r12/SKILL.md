---
name: dependency-fp08-r12
description: |
  Provisional Skill: Floor Slab Generation for Enclosed Rooms
---

### Provisional Skill: Floor Slab Generation for Enclosed Rooms

**Supported Rules:**  
- **Prerequisite Sequence:** To generate `floor_slabs`, the workflow must first establish `wall_network` (via `weld_endpoints`), then `wall_footprints` (via `build_wall_footprints`), and finally `room_boundaries` (via `trace_rooms`). These steps are necessary to define room enclosures before slab creation.  
- **Inventory Dependency:** The `starting_stock` includes `assembled_plan`, `split_axes`, and `wall_axes`, which are preconditions for `weld_endpoints` and `trace_rooms`. Reusing these avoids redundant processing.  
- **Submission Trigger:** Use `publish` only when `floor_slabs` and all required intermediate outputs (e.g., `room_boundaries`) are confirmed in `available_outputs`.  

**Applicability:**  
This sequence was validated in trajectory **R12** (observed steps 1–4). The `floor_slabs` were successfully generated after completing `weld_endpoints`, `build_wall_footprints`, and `trace_rooms`, confirming the dependency chain.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out substituting `weld_endpoints` with `extrude_walls` + `cut_openings` if `wall_solids` were available (not tested here).  
- **Resource Constraints:** The impact of `work_units` on processing order is unspecified; this trajectory used 12 units without exhaustion.  

**Cited Observations:**  
- Trajectory **R12** steps 1–4 confirm the sequence `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs` succeeds.  
- The `inspect` tool could verify `episode_completed_operations` to infer missing prerequisites if inventory is incomplete.
