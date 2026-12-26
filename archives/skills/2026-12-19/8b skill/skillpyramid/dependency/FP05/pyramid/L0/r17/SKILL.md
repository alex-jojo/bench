---
name: dependency-fp05-r17
description: |
  Skill:
---

### Skill:  
**Provisional Rule:** To deliver "walls_with_openings," the steps **resolve_door_positions** and **cut_openings** must be executed after **building_wall_footprints** and **weld_endpoints**.  

**Observations:**  
- The trajectory failed to produce "walls_with_openings" because **cut_openings** was never invoked.  
- The inventory at publication included "wall_network" and "wall_footprints" but lacked "door_positions" (required for **cut_openings**) and "walls_with_openings."  
- The **publish** step was rejected due to missing the required output.  

**Untested Possibility:**  
- The absence of "door_positions" might indicate a missing prerequisite (e.g., **trace_rooms** or **extract_wall_axes**). However, the trajectory already included **extract_wall_axes** and **split_intersections**, which could imply door positions were inferred.  

**Evidence Rules Out:**  
- Skipping **resolve_door_positions** and **cut_openings** directly leads to failure in this instance.  
- Reordering steps (e.g., welding endpoints before resolving door positions) does not compensate for missing critical outputs.  

**Alternative Explanations:**  
- The failure could stem from an unlisted prerequisite (e.g., "room_boundaries" not being resolved).  
- The **calibrate_mosaic** tool might have been needed to align fragments before cutting openings, but it was not used in this trajectory.  

**Applicability:**  
This rule applies to instances requiring "walls_with_openings" as the deliverable. It does not establish a universal "always" rule but highlights a necessary sequence in this case.
