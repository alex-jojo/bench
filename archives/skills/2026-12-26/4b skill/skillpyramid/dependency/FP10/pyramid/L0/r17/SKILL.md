---
name: dependency-fp10-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations must include `cut_openings` after `resolve_door_positions` to create `walls_with_openings`, as the final `publish` was rejected without this step.  

**Observations Establish:**  
- The trajectory completed `resolve_door_positions` (producing `door_positions`) but skipped `cut_openings`, which is required to incorporate door openings into wall solids.  
- The `publish` failure confirms that `walls_with_openings` (required for `complete_model`) was not generated, as `cut_openings` was unexecuted.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could door openings be resolved without cutting them (e.g., via alternative modeling steps)?  
- **Ruled-Out:** The evidence confirms that `cut_openings` is necessary to align door positions with wall solids, as the `publish` failure occurred without this step.  

**Alternative Explanations:**  
- The `complete_model` might require additional steps (e.g., `stitch_sheets` or `calibrate_mosaic`) not executed in this trajectory.  
- The rejection could stem from incomplete inventory (e.g., missing `wall_solids` or `floor_slabs`) despite their presence in the final inventory.  

**Applicability:**  
This skill applies to workflows where door openings must be explicitly cut into walls, ensuring alignment with scheduled positions. The missing `cut_openings` step directly caused the `publish` rejection, highlighting its critical role.
