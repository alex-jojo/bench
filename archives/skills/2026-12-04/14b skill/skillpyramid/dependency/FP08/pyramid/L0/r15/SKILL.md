---
name: dependency-fp08-r15
description: |
  Provisional Skill: **Build Floor Slabs After Room Boundaries Are Traced**
---

### Provisional Skill: **Build Floor Slabs After Room Boundaries Are Traced**

**Supported Rules**  
- **Observations**: In trajectory `R15`, the `trace_rooms` operation (producing `room_boundaries`) was completed before attempting to publish. However, the required output `floor_slabs` was never generated, leading to a rejected publication. This establishes that `build_floor_slabs` must be executed **after** `trace_rooms` to fulfill the deliverable.  
- **Applicability**: The `build_floor_slabs` tool is necessary to generate `floor_slabs`, which is explicitly required for the task. The existing inventory (`starting_stock`) already includes `assembled_plan`, `split_axes`, and `wall_network`, implying room geometry is pre-established.  

**Unresolved Cases**  
- **Untested Possibility**: Could `build_floor_slabs` require additional prerequisites (e.g., `wall_footprints` or `room_boundaries`)? While `trace_rooms` was executed, the direct dependency between `room_boundaries` and `build_floor_slabs` is inferred but not explicitly validated in this trajectory.  
- **Evidence Rules Out**: Repeating prior steps (e.g., `extrude_walls`, `cut_openings`) or omitting `build_floor_slabs` permanently voids the candidate, as seen in the failed submission.  

**Action Plan**  
1. Execute `build_floor_slabs` **after** `trace_rooms` confirms `room_boundaries`.  
2. Verify `floor_slabs` is in the inventory before using `publish`.  

**Cited Trajectory**: R15 (failed publication due to missing `floor_slabs`).
