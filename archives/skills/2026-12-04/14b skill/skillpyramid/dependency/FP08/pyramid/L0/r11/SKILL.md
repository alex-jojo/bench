---
name: dependency-fp08-r11
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency

**Supported Rule:**  
To successfully resolve door positions (`resolve_door_positions`), the `walls_with_openings` artifact must be present in the inventory. This requires executing `cut_openings` after `extrude_walls` to define openings in the wall solids.  

**Applicability:**  
- **Required Sequence:** `extrude_walls` → `cut_openings` → `resolve_door_positions`  
- **Evidence:** In trajectory **R11**, `resolve_door_positions` failed when invoked directly after `extrude_walls`, without prior execution of `cut_openings`. The inventory at that step included `wall_solids` but not `walls_with_openings`, indicating the missing dependency.  

**Unresolved Cases:**  
- Whether `resolve_door_positions` can operate on `wall_solids` alone (without `walls_with_openings`) remains untested. This instance only confirms that the current workflow fails without `cut_openings`.  

**Alternative Explanations:**  
- The failure might also stem from incomplete wall network topology or missing room boundary data, but the trajectory does not provide evidence for these factors.  

**Trajectory Reference:**  
- **R11** (Step 4): `resolve_door_positions` triggered irreversible failure, with `walls_with_openings` absent from `available_outputs`.
