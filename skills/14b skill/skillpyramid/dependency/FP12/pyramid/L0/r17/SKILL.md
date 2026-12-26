---
name: dependency-fp12-r17
description: |
  Provisional Skill: Cut Openings After Resolving Door Positions
---

### Provisional Skill: Cut Openings After Resolving Door Positions

**Supported Rule**:  
To deliver a `complete_model` requiring walls with scheduled door openings, **`cut_openings` must be executed after `resolve_door_positions`** to generate `walls_with_openings`. This step is critical for publication acceptance, as evidenced by the failed submission in trajectory **R17** when `walls_with_openings` was absent.

**Applicability**:  
- **Observed Conditions**: In R17, `resolve_door_positions` (producing `door_positions`) was executed, but `cut_openings` (required to produce `walls_with_openings`) was skipped. The subsequent `publish` attempt failed, confirming that `walls_with_openings` is a required artifact for the deliverable.  
- **Inventory Check**: At step 8, available outputs included `door_positions` and `wall_solids` but not `walls_with_openings`, directly linking the missing step to the publication rejection.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: The necessity of `cut_openings` is confirmed by the failed publication. No alternative path to `walls_with_openings` exists in the toolset.  
- **Untested**: Whether reordering `resolve_door_positions` and `extrude_walls` could optimize the workflow (e.g., resolving door positions before wall extrusion). However, the current trajectory shows `extrude_walls` precedes `resolve_door_positions`, which may be valid but untested.

**Alternative Explanations**:  
- The failure might also stem from missing `build_wall_footprints` or `weld_endpoints`, but these were successfully executed in R17. The sole missing required output was `walls_with_openings`, directly tied to the omitted `cut_openings` step.  

**Actionable Insight**:  
Future tasks must ensure `cut_openings` is invoked **after** `resolve_door_positions` and **after** `extrude_walls` (to use `wall_solids` as input). This aligns with the dependency chain:  
`extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
