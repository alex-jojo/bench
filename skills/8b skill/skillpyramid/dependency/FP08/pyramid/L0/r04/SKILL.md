---
name: dependency-fp08-r04
description: |
  Skill: Wall Openings Require Extrusion and Cutting
---

### Skill: Wall Openings Require Extrusion and Cutting  
**Supported Rule**: To produce `walls_with_openings`, the intermediate outputs `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`) must be used as inputs for `cut_openings`.  
**Applicability**: This rule applies when the target output is `walls_with_openings` and the starting inventory includes `wall_footprints`, `split_axes`, and `metric_mosaic` (as in this instance).  
**Unresolved Case**: The trajectory failed to execute `extrude_walls` or `cut_openings`, bypassing the required steps. This does not establish a universal rule but highlights a critical missing link in this instance.  
**Alternative Explanation**: If `walls_with_openings` were already present in the starting stock, the steps would differ. However, the observed failure rules out this possibility here.  
**Cited Evidence**: Trajectory R04’s submission failed due to absence of `walls_with_openings` in `available_outputs`, confirming the necessity of `extrude_walls` → `cut_openings` sequence.
