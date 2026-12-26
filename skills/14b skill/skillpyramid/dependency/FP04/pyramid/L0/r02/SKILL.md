---
name: dependency-fp04-r02
description: |
  Provisional Skill: **Cut Openings After Resolving Door Positions**
---

### Provisional Skill: **Cut Openings After Resolving Door Positions**

**Supported Rules & Observations (Trajectory R02):**  
- **Required Output:** `walls_with_openings` (target of work order).  
- **Critical Dependency:** `cut_openings` must be executed **after** `resolve_door_positions` (which produces `door_positions`) and `extrude_walls` (which produces `wall_solids`).  
  - Observed failure: Publication was rejected because `walls_with_openings` was missing from inventory.  
  - `cut_openings` was never called in the trajectory, despite `wall_solids` and `door_positions` being available after step 7.  

**Untested Possibility:**  
- Whether `trace_rooms` or `build_floor_slabs` are strictly necessary for `cut_openings` (they were executed but not confirmed as required).  

**Evidence-Ruled-Out Cases:**  
- **Skipping `cut_openings`:** The trajectory’s failed publication confirms this step is mandatory for the deliverable.  
- **Publishing without `walls_with_openings`:** The system explicitly rejected submission without this artifact.  

**Alternative Explanations (Unconfirmed):**  
- Could `stitch_sheets` or `calibrate_mosaic` indirectly influence `cut_openings`? Unlikely, as their outputs (`assembled_plan`, `metric_mosaic`) were already in starting_stock.  

**Action Plan for Future Tasks:**  
1. After `extrude_walls` (producing `wall_solids`) and `resolve_door_positions` (producing `door_positions`), execute `cut_openings` to generate `walls_with_openings`.  
2. Confirm `walls_with_openings` is in inventory before calling `publish`.  
3. Avoid redundant steps like `build_floor_slabs` unless explicitly required by the deliverable.  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always cut openings last"), but this case establishes a necessary condition for success.
