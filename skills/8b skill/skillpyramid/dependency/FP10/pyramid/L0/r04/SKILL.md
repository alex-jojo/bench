---
name: dependency-fp10-r04
description: |
  Skill: **Floor Slab Construction Dependency**
---

### Skill: **Floor Slab Construction Dependency**
**Rule:** After tracing room boundaries (`trace_rooms`), `build_floor_slabs` must be executed to complete the `complete_model` deliverable.  
**Applicability:** This rule applies when `room_boundaries` is present but `floor_slabs` are missing from the inventory, and publication is attempted without them.  
**Observations:**  
- Trajectory R04 failed publication because `floor_slabs` were absent (not produced in steps 1–7).  
- `trace_rooms` (step 3) generated `room_boundaries`, but `build_floor_slabs` was omitted, leaving a critical gap in the model.  
**Unresolved Cases:**  
- Could `floor_slabs` be built earlier (e.g., before `trace_rooms`)? The evidence does not test this alternative.  
- Might `floor_slabs` be inferred from other outputs (e.g., `source_sheets`)? No such dependency is established in the trajectory.  
**Caveat:** A single failure does not confirm a universal rule; `floor_slabs` may still be optional in other contexts.  

**Cited Trajectory:** R04 (publication rejected due to missing `floor_slabs`).
