---
name: dependency-fp12-r07
description: |
  Provisional Skill: Door Position Calibration Dependency
---

### Provisional Skill: Door Position Calibration Dependency  
**Rule:** To deliver the door-position table, the `resolve_door_positions` tool must be executed to generate `door_positions`, which is a required output for publication.  
**Applicability:** This rule applies when the target deliverable explicitly requires `door_positions` (e.g., "Deliver the scheduled door positions in model coordinates").  
**Observations:**  
- In trajectory **R07**, the `resolve_door_positions` tool was omitted, resulting in `door_positions` missing from the inventory. The `publish` step failed due to incomplete artifacts.  
- The available outputs after steps 1–3 included `split_axes`, `wall_network`, and `room_boundaries`, but not `door_positions`, confirming its absence.  
**Untested Possibility:** Could `door_positions` be derived from other outputs (e.g., `wall_solids` or `assembled_plan`)? The evidence rules this out, as no tool in the context produces `door_positions` except `resolve_door_positions`.  
**Alternative Explanation:** If `door_positions` were already present in `starting_stock`, this rule would not apply. However, the initial inventory explicitly lists `assembled_plan`, `metric_mosaic`, and `source_sheets`, not `door_positions`.  
**Outcome:** The trajectory failed due to missing `door_positions`, validating the necessity of `resolve_door_positions` for the deliverable.  

**Citation:** Trajectory R07 (FP12) demonstrates that omitting `resolve_door_positions` leads to publication rejection, confirming its critical role.
