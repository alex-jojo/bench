---
name: dependency-fp02-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence Requirement for Walls with Openings**  
To produce `walls_with_openings`, the tools `extrude_walls` (to generate `wall_solids`) and `cut_openings` (to create openings) must be executed in sequence. This is inferred from the failure of trajectory R10, which omitted these steps, resulting in the absence of `walls_with_openings` at submission.  

### Observations:  
- **Ruled Out**: The trajectory R10 failed to produce `walls_with_openings` because it skipped `extrude_walls` and `cut_openings`. The available outputs after step 4 included `split_axes`, `wall_axes`, `metric_mosaic`, and `assembled_plan`, but not `wall_solids` or `walls_with_openings`.  
- **Supported Rule**: `cut_openings` requires `wall_solids` as input (implied by tool dependencies). Since `wall_solids` was not generated in R10, `walls_with_openings` could not be produced.  
- **Unresolved Case**: The absence of `wall_solids` in the starting stock (only `source_sheets` was listed) confirms that `extrude_walls` is mandatory. However, alternative workflows (e.g., using pre-existing `wall_solids` from another process) are not tested here.  

### Citation:  
Trajectory R10 (FP02) demonstrates that omitting `extrude_walls` and `cut_openings` leads to a failed submission, establishing the necessity of these steps for the deliverable.
