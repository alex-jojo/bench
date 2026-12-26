---
name: dependency-fp01-r16
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions`, the wall structure must first be processed through `split_intersections` and `weld_endpoints` to create a coherent `wall_network`. This sequence ensures the spatial relationships required for accurate door positioning.

**Applicability:**  
- **Required Inputs:** `wall_axes` (from starting_stock) must be split (`split_intersections`) and welded (`weld_endpoints`) to form `wall_network`.  
- **Direct Output:** `resolve_door_positions` produces `door_positions` only after `wall_network` is confirmed in the inventory.  
- **Observation Evidence (Trajectory R16):**  
  - `split_intersections` → `split_axes` (step 1).  
  - `weld_endpoints` → `wall_network` (step 2).  
  - `resolve_door_positions` → `door_positions` (step 3).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `resolve_door_positions` bypass `split_intersections`/`weld_endpoints` if `wall_network` is already present in starting_stock? (Not confirmed here.)  
- **Ruled Out:** `resolve_door_positions` cannot succeed without prior wall structure processing (e.g., no `wall_network` in starting_stock).  

**Alternative Explanations:**  
- If `wall_network` is pre-existing in starting_stock, `split_intersections` and `weld_endpoints` might be skipped.  
- Other tools (e.g., `extrude_walls` → `wall_solids` → `cut_openings`) might theoretically generate `door_positions` indirectly, but this trajectory does not test that path.  

**Note:** This rule is provisional and derived from a single trajectory. Further validation is needed to confirm generalizability.
