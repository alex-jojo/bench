---
name: dependency-fp08-r07
description: |
  Provisional Skill: Resolve Door Positions After Wall Extrusion
---

### Provisional Skill: Resolve Door Positions After Wall Extrusion

**Supported Rule**:  
To generate the required `door_positions` output for a door-position table, execute the `resolve_door_positions` tool **after** `extrude_walls` has completed. This sequence ensures wall solids are fully defined before locating openings.

**Applicability**:  
- Observed in trajectory **R07**: The attempt to publish failed because `door_positions` was not in the inventory. The available outputs after `extrude_walls` included `wall_solids`, but `resolve_door_positions` was never invoked.  
- The `resolve_door_positions` tool directly produces `door_positions`, which is the target deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` require intermediate steps like `cut_openings` or `build_wall_footprints` as prerequisites? The evidence does not confirm this, as those tools were used in R07 without resolving the door positions.  
- **Evidence-Ruled Out**: The trajectory confirms that `extrude_walls` alone is insufficient to generate `door_positions` without explicitly calling `resolve_door_positions`.  

**Alternative Explanations**:  
- If `cut_openings` were required before `resolve_door_positions`, the failure in R07 might have been due to missing prior steps. However, the tools’ descriptions do not specify such dependencies, and `cut_openings` was not used in this case.  

**Actionable Insight**:  
Future tasks requiring `door_positions` should prioritize:  
1. `extrude_walls` → 2. `resolve_door_positions` → 3. `publish`.  
This sequence avoids voiding the candidate and ensures the deliverable is complete.
