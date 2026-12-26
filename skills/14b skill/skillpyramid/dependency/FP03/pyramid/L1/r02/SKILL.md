---
name: dependency-fp03-r02
description: |
  Provisional Skill: Floor Slab Dependency for Model Completion
---

### Provisional Skill: Floor Slab Dependency for Model Completion

**Observations Establish:**  
- The trajectory successfully completed wall construction (via `weld_endpoints`, `extrude_walls`, `cut_openings`) and door positioning but failed publication.  
- The `complete_model` target requires **floor_slabs**, which were never produced in the trajectory. The `build_floor_slabs` tool was unused, and its output (`floor_slabs`) was absent from the final inventory.  

**Evidence Rules Out:**  
- A valid `complete_model` without `floor_slabs` (confirmed by the rejected `publish` step).  

**Untested Possibility:**  
- Whether `build_floor_slabs` is required for `complete_model` (trajectory did not attempt it).  

**Applicability:**  
- If the deliverable requires room floors, `build_floor_slabs` must be executed after generating `room_boundaries` via [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries].  

**Unresolved Cases:**  
- Alternative paths to generate `floor_slabs` (e.g., via untested tools or inferred dependencies).  

**Trajectory ID:** R02  
**Key Missing Step:** `build_floor_slabs` (requires `room_boundaries` from trace-rooms-for-room-boundaries).

## Workflow
1. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]
2. Execute `build_floor_slabs` using the generated `room_boundaries` to produce `floor_slabs`.
