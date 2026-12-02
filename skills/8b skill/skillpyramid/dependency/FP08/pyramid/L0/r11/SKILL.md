---
name: dependency-fp08-r11
description: |
  Skill: Resolving Door Positions Requires Prior Wall Openings
---

### Skill: Resolving Door Positions Requires Prior Wall Openings

**Supported Rule:**  
To successfully resolve door positions (`resolve_door_positions`), the intermediate output `walls_with_openings` must be present. This is inferred from the failure of `resolve_door_positions` in trajectory R11, where the action was voided despite having `wall_solids` but no `walls_with_openings`. The absence of openings data directly correlates with the irreparable failure, establishing a dependency.

**Applicability:**  
This rule applies when the target output is `door_positions` and the inventory lacks `walls_with_openings`. It is specific to instances where wall openings are required for positional calibration.

**Unresolved Cases:**  
- **Alternative Path:** If `walls_with_openings` is not explicitly generated (e.g., via `cut_openings`), could `resolve_door_positions` still succeed through other means? The evidence does not confirm or deny this, as the trajectory terminates on failure.  
- **Tool Dependencies:** The tool `cut_openings` is not explicitly used in R11, but its output is critical. Future instances may require testing whether `cut_openings` is mandatory or if openings can be inferred from other outputs like `wall_solids`.

**Citations:**  
- Trajectory R11: `resolve_door_positions` failed due to missing `walls_with_openings` (step 4).  
- Tool `cut_openings` produces `walls_with_openings`, which is not present in the starting stock or intermediate steps of R11.
