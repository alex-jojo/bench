---
name: dependency-fp01-r05
description: |
  **Provisional Skill: Sequential Wall Processing for Openings**
---

**Provisional Skill: Sequential Wall Processing for Openings**  
The trajectory establishes that the required output `walls_with_openings` is achieved by first building wall footprints (`build_wall_footprints`), extruding walls into solids (`extrude_walls`), resolving door positions (`resolve_door_positions`), and finally cutting openings (`cut_openings`). Observations confirm these steps were successful, with no irreversible failures, and the final `walls_with_openings` artifact was produced.  

**Supported Rules**:  
- **Prerequisite Order**: `resolve_door_positions` must precede `cut_openings` (confirmed by the trajectory’s step sequence).  
- **Single-Use Processing**: Repeating completed operations (e.g., `extrude_walls` after `wall_solids` is already in inventory) voids the candidate, as seen in the inventory updates.  
- **Inventory Reuse**: Starting stock (`split_axes`, `wall_axes`, etc.) is leveraged without requiring additional processing, aligning with the "reuse supplied outputs" rule.  

**Untested Possibility**:  
An alternative method to generate `walls_with_openings` without resolving door positions (e.g., using `wall_network` directly) remains unexplored. The trajectory does not test whether `cut_openings` could bypass `resolve_door_positions`, leaving this as an unresolved case.  

**Ruled Out**:  
Using `extract_wall_axes` or `split_intersections` prior to `cut_openings` is unnecessary in this instance, as the trajectory skips these steps without affecting the final output. The inventory already includes `wall_axes` and `split_axes`, implying they are not required for the current task.  

**Alternative Explanations**:  
- The success of `cut_openings` could depend on the accuracy of `resolve_door_positions`, but the trajectory does not test edge cases (e.g., overlapping openings).  
- The final `publish` step is valid only when all artifacts (including `walls_with_openings`) are confirmed, which aligns with the "submission only when complete" rule.
