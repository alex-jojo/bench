---
name: dependency-fp04-r08
description: |
  Provisional Skill: Wall Openings Require Door Position Calibration
---

### Provisional Skill: Wall Openings Require Door Position Calibration  
**Supported Rules:**  
1. **Dependency Chain:** To produce `walls_with_openings`, the step `resolve_door_positions` must succeed first. This step locates openings in model coordinates, which is a prerequisite for `cut_openings`.  
2. **Calibration Precedence:** Calibration steps (`stitch_sheets`, `calibrate_mosaic`) must precede wall-axis extraction (`extract_wall_axes`) and splitting (`split_intersections`) to ensure alignment of fragments.  
3. **Failure Mode:** If `resolve_door_positions` fails (as in trajectory R08), the workflow cannot proceed to cut openings, even if other steps are completed.  

**Observations:**  
- Trajectory R08 completed steps up to `weld_endpoints` (producing `wall_network`), but `resolve_door_positions` failed irreversibly, voiding the candidate.  
- The required output `walls_with_openings` was never generated, confirming that the missing step `cut_openings` (which depends on `door_positions`) was unexecuted.  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure of `resolve_door_positions` might stem from unmet prerequisites (e.g., missing `wall_network` or unaligned sheets), but the trajectory’s steps already included `stitch_sheets` and `weld_endpoints`, suggesting alignment was achieved.  
- **Untested Possibility:** If `resolve_door_positions` had succeeded, would `cut_openings` then complete? The trajectory does not confirm this, so the relationship between these steps remains conditional.  

**Applicability:** This skill applies to workflows requiring wall openings, where door positioning calibration is critical. It does not establish an "always" rule but highlights a necessary sequence in this instance.
