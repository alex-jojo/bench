---
name: dependency-fp01-r13
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Rule:** To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **after** constructing wall footprints (`build_wall_footprints`) and **before** publication.  

**Applicability:**  
- **Established by observations:** The trajectory (R13) completes `build_wall_footprints` (step 4) but skips `resolve_door_positions`, leading to a publication rejection (step 5). This confirms that `door_positions` is a prerequisite for submission.  
- **Untested possibility:** The absence of `resolve_door_positions` in the trajectory does not prove it is always required, but the failed publication rules out completing the task without it in this context.  

**Unresolved Cases:**  
- The tool `resolve_door_positions` is not explicitly called in the trajectory, so its dependency on prior outputs (e.g., `wall_solids` or `wall_network`) remains unverified.  
- Alternative paths (e.g., using `calibrate_mosaic` or `trace_rooms`) might indirectly enable door positioning, but the evidence does not confirm or refute this.  

**Citation:** Trajectory R13 (step 5: publication rejection) validates that `door_positions` is a required artifact for submission, while the absence of `resolve_door_positions` in the workflow explains the failure.
