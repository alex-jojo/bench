---
name: dependency-fp04-r08
description: |
  Skill: Wall Openings Require Extruded Walls and Door Positions
---

### Skill: Wall Openings Require Extruded Walls and Door Positions  
**Supported Rules:**  
1. **Extrude walls first**: To generate `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) is mandatory. This was missing in the failed trajectory (R08), as `extrude_walls` was not executed.  
2. **Door positions depend on wall solids**: The `resolve_door_positions` tool requires `wall_solids` as input to locate openings in model coordinates. The failure in step 6 (R08) confirms this dependency, as the tool voided the candidate when called without valid inputs.  
3. **Order of operations**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is the required sequence. Skipping `extrude_walls` invalidates subsequent steps.  

**Unresolved Cases:**  
- **Alternative input for `resolve_door_positions`**: Could door positions be derived from earlier outputs like `wall_axes` or `split_axes`? The evidence (R08) rules this out, as the tool failed without `wall_solids`.  
- **Parallel processing**: Could `resolve_door_positions` and `extrude_walls` be reordered? The trajectory’s failure suggests `extrude_walls` must precede it.  

**Applicability:** This rule applies to workflows requiring `walls_with_openings` as the final output. Avoid calling `resolve_door_positions` or `cut_openings` without first generating `wall_solids`.  

**Cited Evidence:** Trajectory R08’s step 6 failure (voided candidate) and missing `wall_solids` in the inventory.
