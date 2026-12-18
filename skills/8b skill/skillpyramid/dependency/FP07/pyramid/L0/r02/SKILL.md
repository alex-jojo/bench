---
name: dependency-fp07-r02
description: |
  Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**
---

### Provisional Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Floor Slabs Must Be Built Before Publishing**: The trajectory's failed publication (step 7) indicates that the `complete_model` deliverable requires `floor_slabs` (produced by `build_floor_slabs`) as a missing artifact. This is inferred from the absence of `floor_slabs` in the final `available_outputs` list, despite all other components (e.g., `walls_with_openings`, `room_boundaries`) being present.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires both wall structures and floor slabs (as implied by the work order's title: "Deliver the room floors and walls...").  
- It is **not universally applicable** to all instances, as the failure here could stem from other untested dependencies (e.g., missing calibration steps like `calibrate_mosaic`).  

**Unresolved Cases:**  
- **Alternative Explanation**: The publication rejection might stem from a missing calibration step (e.g., `calibrate_mosaic` not being executed). However, the trajectory does not include this tool in the steps, and the starting stock includes `east_metric` and `west_metric`, which could be prerequisites for calibration.  
- **Untested Possibility**: The `complete_model` might require additional artifacts (e.g., `metric_mosaic`) not accounted for in the trajectory.  

**Citation:**  
- Trajectory `R02` (instance `FP07`) shows the absence of `floor_slabs` in the final inventory, directly correlating with the publication rejection. The steps do not include `build_floor_slabs`, ruling out its completion in this case.  

**Note**: This skill is provisional and cannot establish an "always" rule. Further testing is required to confirm if `floor_slabs` are universally necessary or if this instance's failure was due to other unobserved factors.
