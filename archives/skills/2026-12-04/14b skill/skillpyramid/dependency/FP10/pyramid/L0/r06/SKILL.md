---
name: dependency-fp10-r06
description: |
  Provisional Skill: Room Floor Slab Construction
---

### Provisional Skill: Room Floor Slab Construction

**Supported Rule:**  
To generate `floor_slabs`, the system must first execute `trace_rooms` to produce `room_boundaries`. This is required because the trajectory failed at `publish` due to missing `floor_slabs`, and `room_boundaries` were never generated in the observed steps (trajectory R06). The available outputs after step 3 included `wall_network` but not `room_boundaries`, indicating that `trace_rooms` was not completed before attempting to build slabs.

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the starting stock includes `assembled_plan` (as in R06). The absence of `room_boundaries` in the inventory directly prevents `build_floor_slabs` from being executed, as inferred from the rejected publication attempt.

**Unresolved Cases:**  
- Whether `wall_network` alone could substitute for `room_boundaries` in `build_floor_slabs` (untested in this trajectory).  
- If `trace_rooms` is optional when `assembled_plan` already encodes room boundaries (not confirmed here).  

**Evidence:**  
- Trajectory R06: `trace_rooms` was never called, and `room_boundaries` were absent when `publish` was attempted.  
- The system’s rejection of `publish` confirms that `floor_slabs` were not in the inventory, ruling out the possibility of building slabs without `room_boundaries`.
