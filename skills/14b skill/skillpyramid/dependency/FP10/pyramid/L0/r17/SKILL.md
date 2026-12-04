---
name: dependency-fp10-r17
description: |
  Provisional Skill: **Cut Wall Openings After Extrusion for Complete Model**
---

### Provisional Skill: **Cut Wall Openings After Extrusion for Complete Model**

**Supported Rules:**  
- **Applicability:** To deliver a `complete_model` requiring scheduled door openings, **`cut_openings`** must be executed **after** `extrude_walls` and **after** `resolve_door_positions` (which provides `door_positions`).  
- **Observations from Trajectory R17:**  
  - Steps up to `extrude_walls` (producing `wall_solids`) were completed successfully.  
  - `resolve_door_positions` was executed, yielding `door_positions`, but **`cut_openings`** was never called.  
  - The final `publish` failed, indicating the required `walls_with_openings` (output of `cut_openings`) was missing from the inventory.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that `cut_openings` is **required** for `complete_model` (as its absence caused publication failure).  
- **Untested:** Whether alternative sequences (e.g., reordering `cut_openings` earlier) could work—though the rules do not prohibit such reordering, the failure here suggests the step was omitted.  

**Alternative Explanations Preserved:**  
- The failure might also stem from missing dependencies for `cut_openings` (e.g., incomplete `wall_solids`), but the trajectory shows `wall_solids` was confirmed. Thus, the most direct missing link is the `cut_openings` step itself.  

**Actionable Insight:**  
Always execute `cut_openings` **after** `extrude_walls` and **after** `resolve_door_positions` when `walls_with_openings` is required for submission.
