---
name: dependency-fp11-r15
description: |
  Skill: Resolving Door Positions Requires Explicit Calibration and Axis Processing
---

### Skill: Resolving Door Positions Requires Explicit Calibration and Axis Processing  
**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` must be executed **after** `split_intersections` and `weld_endpoints` to ensure accurate model coordinates for openings.  
   - *Observation:* Trajectory R15 failed to generate `door_positions` despite completing `split_intersections` (step 1) and `weld_endpoints` (step 2). The missing `resolve_door_positions` step directly correlates with the publication rejection (step 4).  
   - *Applicability:* This sequence is critical for aligning openings with calibrated axes.  

2. **Calibration Prerequisite:** `resolve_door_positions` requires `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`) to establish a common frame.  
   - *Observation:* The starting stock included `assembled_plan`, `east_metric`, and `west_metric`, which are prerequisites for `resolve_door_positions`.  
   - *Applicability:* These inputs are necessary for coordinate alignment but were not used in the failed trajectory.  

**Unresolved Cases:**  
- **Alternative Path:** Could `trace_rooms` (step 3) indirectly infer door positions?  
  - *Ruled Out:* `trace_rooms` produces `room_boundaries`, not door positions. The trajectory’s failure confirms this tool alone cannot fulfill the target.  
  - *Untested Possibility:* If `wall_solids` or `cut_openings` were used earlier, might they implicitly define door positions?  
    - *Evidence:* The starting stock lacks `wall_solids` or `cut_openings`, and the trajectory did not include these steps.  

**Conclusion:**  
The trajectory’s failure establishes that `resolve_door_positions` is mandatory for the target output. However, its placement in the workflow (e.g., after `split_intersections`/`weld_endpoints`) remains untested. Other tools cannot substitute for this step under the given constraints.
