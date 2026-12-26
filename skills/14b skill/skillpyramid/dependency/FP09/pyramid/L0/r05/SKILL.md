---
name: dependency-fp09-r05
description: |
  Provisional Skill: Wall Model Construction with Openings
---

### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, the sequence **build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings** is required. This chain ensures wall geometry is defined, openings are positioned, and then cut into the solids. The `publish` step succeeds only when all dependencies (`walls_with_openings`, `door_positions`, etc.) are confirmed in inventory.

**Applicability:**  
- **Observed Conditions (Trajectory R05):** Starting stock included `assembled_plan`, `wall_network`, and `split_axes`, but `walls_with_openings` was missing. The steps above filled this gap.  
- **Confirmed Dependency Chain:** `build_wall_footprints` (creates base geometry) → `extrude_walls` (forms 3D solids) → `resolve_door_positions` (maps openings to model coordinates) → `cut_openings` (applies cuts to solids).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `resolve_door_positions` be deferred until after `cut_openings`? The evidence does not rule this out, but the trajectory’s success depends on resolving positions before cutting.  
- **Alternative Paths:** If `wall_solids` were pre-existing in starting_stock, `extrude_walls` might be skipped. However, this case assumes `wall_solids` were not available initially.  

**Caveats:**  
- A single trajectory cannot confirm universal rules (e.g., "always" require `resolve_door_positions`).  
- Inventory state (e.g., pre-existing `wall_solids`) could alter the required steps.  

**Trajectory Evidence:**  
- R05 successfully used the chain to achieve `walls_with_openings` and publication.  
- Intermediate outputs like `wall_footprints` and `door_positions` were critical for subsequent steps.
