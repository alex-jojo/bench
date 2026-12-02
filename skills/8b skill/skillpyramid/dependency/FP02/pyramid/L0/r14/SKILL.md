---
name: dependency-fp02-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence of Operations for Walls with Openings**  
- **Required Steps**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
- **Established by Observations**:  
  - The trajectory (R14) confirms that these steps produce the required output `walls_with_openings` without irreversible failures.  
  - Intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) are critical for subsequent processing.  
  - The successful publication of `walls_with_openings` validates the workflow under the recorded conditions.  

### Untested Possibility vs. Ruled Out Cases:  
- **Untested Possibility**: Could `cut_openings` be executed without `resolve_door_positions`?  
  - **Evidence**: The trajectory explicitly uses `resolve_door_positions` as a prerequisite for `cut_openings`, but no alternative path is tested here.  
- **Ruled Out**: Skipping `extrude_walls` (e.g., using `wall_footprints` directly) would fail, as `cut_openings` requires `wall_solids` (observed in R14's available_outputs after `extrude_walls`).  

### Alternative Explanations:  
- The dependency on `resolve_door_positions` might not always be necessary (e.g., if openings are predefined), but the evidence here confirms its role in this instance.  
- The order of `build_wall_footprints` → `extrude_walls` is critical; reversing these steps would void the workflow (as `extrude_walls` depends on `wall_footprints`).  

This skill applies to cases where wall solids and door positions are required for openings, but does not generalize to scenarios with different input configurations.
