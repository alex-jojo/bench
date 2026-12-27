---
name: dependency-fp01-r03
description: |
  [reuse skill: wall_modification | when: processing walls, openings, and floor slabs | provides: wall modifications, openings resolution, and floor slab creation]. Provisional Skill: The trajectory establishes that the required deliverable "complete_model" was not achieved because the critical operation `build_floor_slabs` (producing `floor_slabs`) was omitted, despite being part of the starting_stock. The evidence rules out the possibility that `build_floor_slabs` was executed, as no step in the trajectory includes it in `available_outputs`.
---

**Supported Rules:**  
1. **Missing Output Rule:** The absence of `floor_slabs` in the final inventory (and no prior step producing it) confirms that the deliverable was incomplete.  
2. **Single-Use Processing Rule:** Repeating or skipping required operations (e.g., `build_floor_slabs`) voids the candidate, as seen when `publish` was rejected.  

**Unresolved Cases:**  
- The untested possibility that `floor_slabs` could have been generated via an alternative path (e.g., reusing `assembled_plan` directly) is not ruled out by the evidence.  
- The role of `trace_rooms` (producing `room_boundaries`) in completing the model remains unverified, as it was not executed in the trajectory.  

**Citations:**  
- Trajectory ID: `R03`, Step 1–6.  
- Final observation: `publication_rejected` with `floor_slabs` missing from `available_outputs`.
