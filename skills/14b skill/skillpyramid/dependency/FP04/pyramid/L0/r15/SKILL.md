---
name: dependency-fp04-r15
description: |
  Provisional Skill: **Room Floor Slab Construction**
---

### Provisional Skill: **Room Floor Slab Construction**

**Supported Rule:**  
To deliver `floor_slabs` for enclosed rooms, **`build_floor_slabs` must be executed after `trace_rooms` produces `room_boundaries`**. This step is required to generate the target output, as evidenced by the failed publication in trajectory **R15**, where `floor_slabs` were absent from the inventory despite completing `trace_rooms` and `resolve_door_positions`.

**Applicability:**  
- **Observations:**  
  - `trace_rooms` (step 2) successfully produced `room_boundaries`, indicating room geometry is defined.  
  - `build_floor_slabs` was never invoked, leaving `floor_slabs` ungenerated.  
  - The failed `publish` (step 4) confirms that `floor_slabs` are required for acceptance.  

- **Untested Possibility:**  
  Could `floor_slabs` be derived from `wall_footprints` or `wall_network` without explicit `build_floor_slabs`? The evidence does not rule this out, but the instance rules require explicit tool use for output generation.  

- **Evidence-Ruled-Out Cases:**  
  - `extrude_walls` (step 1) and `resolve_door_positions` (step 3) do not contribute to `floor_slabs`.  
  - `metric_mosaic` and `assembled_plan` are irrelevant to floor slab construction in this context.  

**Action Plan for Future Tasks:**  
1. After `trace_rooms` confirms `room_boundaries`, invoke `build_floor_slabs` to generate `floor_slabs`.  
2. Verify `floor_slabs` is in the inventory before using `publish`.  

**Unresolved Cases:**  
- Whether `build_floor_slabs` requires additional inputs (e.g., `wall_footprints`) not present in the starting_stock.  
- If `room_boundaries` alone suffices for `build_floor_slabs` or if further processing (e.g., `weld_endpoints`) is needed.  

**Cited Trajectory:** R15 (publication rejected due to missing `floor_slabs`).
