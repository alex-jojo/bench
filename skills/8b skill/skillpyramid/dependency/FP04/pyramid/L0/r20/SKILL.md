---
name: dependency-fp04-r20
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls into `wall_solids`, resolve door positions via `resolve_door_positions`, then cut openings using `cut_openings`. This sequence is required when `door_positions` and `wall_solids` are not pre-existing in the inventory.  

**Applicability:**  
- **Established by observations:** Trajectory R20’s success confirms that `cut_openings` depends on both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). The step-by-step completion of these tools before `publish` aligns with the required output `walls_with_openings`.  
- **Untested possibility:** Could `resolve_door_positions` be bypassed if door placements are pre-defined? This case rules out such a shortcut, as `door_positions` was explicitly generated.  
- **Alternative explanations:** If `door_positions` were already available in starting_stock, `resolve_door_positions` might be skipped. However, this instance’s starting_stock lacks it, making the observed sequence mandatory here.  

**Limitation:** This rule applies to cases where `wall_solids` and `door_positions` are not pre-existing. Other workflows might vary based on initial inventory.  

**Citation:** Trajectory R20 (instance FP04) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
