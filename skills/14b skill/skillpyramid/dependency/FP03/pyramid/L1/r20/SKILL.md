---
name: dependency-fp03-r20
description: |
  Provisional Skill: Room Floor Slab Delivery Workflow (with room boundary reuse)
---

### Provisional Skill: Room Floor Slab Delivery Workflow

**Supported Rule**:  
When the target is *"Deliver the floor slab for every enclosed room"* and the required output is `floor_slabs`, the following sequence is valid:  
1. **`weld_endpoints`** (to form `wall_network` from existing `wall_axes`/`split_axes`).  
2. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries].  
3. **`build_floor_slabs`** (to produce `floor_slabs` using `room_boundaries`).  
4. **`publish`** (once `floor_slabs` is confirmed in inventory).  

**Observations from Trajectory R20**:  
- Starting stock included `assembled_plan`, `split_axes`, and `wall_axes`, implying prior calibration/stitching steps were already completed.  
- `weld_endpoints` and the reused `trace-rooms-for-room-boundaries` skill were required to derive `room_boundaries`, which was missing initially.  
- `build_floor_slabs` succeeded immediately after `room_boundaries` was available.  
- Submission via `publish` was valid only after `floor_slabs` was confirmed.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: No need for `extrude_walls` or `cut_openings` (not part of the deliverable).  
- **Untested**: Whether `split_intersections` or `extract_wall_axes` could be skipped if `split_axes` is already in starting_stock.  

**Caveats**:  
- This sequence is provisional; a single example cannot confirm universal dependencies.  
- Alternative paths (e.g., reordering `weld_endpoints`/`trace_rooms`) may exist but were not tested here.  

**Applicability**:  
Use this workflow when the deliverable explicitly requires `floor_slabs` and the starting_stock includes `wall_axes`/`split_axes` but not `room_boundaries`.
