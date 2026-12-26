---
name: dependency-fp12-r11
description: |
  Provisional Skill: Wall Model Construction with Openings
---

### Provisional Skill: Wall Model Construction with Openings

**Supported Rules & Observations**  
- **Required Path**: To deliver `walls_with_openings`, the sequence `extrude_walls → cut_openings` is necessary.  
  - `extrude_walls` generates `wall_solids` (prerequisite for `cut_openings`).  
  - `cut_openings` produces the target `walls_with_openings`.  

- **Observed Valid Steps** (from trajectory **R11**):  
  - `extract_wall_axes`, `split_intersections`, and `weld_endpoints` were successfully executed, producing `wall_network`.  
  - These steps likely contributed to wall structure definition but are not directly required for `walls_with_openings`.  

- **Failed Attempt**:  
  - `resolve_door_positions` was attempted but caused irreversible failure. This step is unrelated to `walls_with_openings` and likely part of an alternative (untested) workflow for door placement.  

- **Unresolved Dependencies**:  
  - The trajectory omitted `extrude_walls` (required to generate `wall_solids` for `cut_openings`).  
  - No evidence confirms whether `extrude_walls` is optional or if `wall_network` can substitute for `wall_solids`.  

**Applicability**  
- This skill applies to tasks requiring `walls_with_openings` when `assembled_plan` and `metric_mosaic` are already available.  
- **Untested Possibility**: `wall_network` might indirectly support `cut_openings` if `wall_solids` are derived from it (not confirmed by evidence).  
- **Evidence-Ruled-Out Possibility**: The path involving `resolve_door_positions` is invalid for this task.  

**Alternative Explanations**  
- The failure at `resolve_door_positions` may stem from missing `door_positions` input or incorrect prior processing.  
- The absence of `extrude_walls` in the trajectory leaves uncertainty about its necessity; it may be redundant if `wall_solids` are already present in `starting_stock` (unconfirmed).  

**Actionable Insight**  
Prioritize `extrude_walls` → `cut_openings` to achieve `walls_with_openings`. Avoid `resolve_door_positions` unless door-coordinate data is explicitly required.
