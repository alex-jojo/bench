---
name: dependency-fp11-r11
description: |
  Skill: **Cut Openings Before Resolving Door Positions**
---

### Skill: **Cut Openings Before Resolving Door Positions**

**Supported Rule:**  
To resolve door positions successfully, the `cut_openings` tool must be executed prior to `resolve_door_positions`. This ensures the `walls_with_openings` output is available as a prerequisite for locating openings in model coordinates.

**Applicability:**  
This rule applies when the target deliverable requires door positioning (e.g., floor slabs for rooms) and the workflow includes wall solids. The failure in trajectory **R11** (step 5) confirms that omitting `cut_openings` leads to a voided candidate, as `resolve_door_positions` depends on `walls_with_openings` (not present in the inventory at step 5).

**Unresolved Cases:**  
- **Alternative Input Sources:** Could other tools (e.g., `calibrate_mosaic`) indirectly provide opening data? The evidence rules this out, as `walls_with_openings` is explicitly required by `resolve_door_positions` (per tool descriptions).  
- **Parallel Processing:** Could `resolve_door_positions` be executed concurrently with `cut_openings`? The trajectory’s linear execution order and the irreversible failure of step 5 suggest dependencies must be sequential.  

**Citation:**  
Trajectory **R11** (step 5) failed due to missing `walls_with_openings`, confirming that `cut_openings` is a required predecessor to `resolve_door_positions`. This aligns with the tool’s documented dependencies.
