---
name: dependency-fp09-r20
description: |
  Provisional Skill: Room Floor Slab Generation Workflow
---

### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rule:**  
When delivering floor slabs for enclosed rooms (`floor_slabs`), the required sequence is:  
1. [reuse skill: process-structural-axes | when: structural base required | provides: split_axes and assembled_plan]  
2. **`weld_endpoints`** (to generate `wall_network` from existing `split_axes`).  
3. **`trace_rooms`** (to derive `room_boundaries` from `wall_network`).  
4. **`build_floor_slabs`** (to produce `floor_slabs` using `room_boundaries`).  

**Applicability:**  
This workflow applies when `assembled_plan` and `split_axes` are present in `starting_stock` (as in trajectory **R20**). The `inspect` tool confirms prior processing of `split_axes` via `episode_completed_operations`.

**Unresolved Cases:**  
- **Untested Possibility:** Could `weld_endpoints` bypass `split_axes` if `wall_axes` are already topologically complete?  
- **Evidence-Ruled-Out Case:** Repeating `build_floor_slabs` after submission voids the candidate (trajectory R20’s final step confirms `publish` is valid only when `floor_slabs` is newly generated).  

**Alternative Explanations:**  
Other workflows (e.g., using `extract_wall_axes` → `split_intersections` → `weld_endpoints`) might achieve the same outcome but were not tested here.  

**Cited Trajectory:** R20 (observed `available_outputs` after each step).
