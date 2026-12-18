---
name: dependency-fp08-r18
description: |
  Provisional Skill: Wall Extrusion and Door Openings
---

### Provisional Skill: Wall Extrusion and Door Openings  
**Supported Rule:**  
To achieve the required deliverable (`complete_model`), wall extrusion (`extrude_walls`) must be followed by `cut_openings` and `resolve_door_positions` to incorporate scheduled door openings.  

**Applicability:**  
This rule applies in cases where the target deliverable explicitly requires door openings (e.g., `complete_model` in this instance). The trajectory `R18` failed because `cut_openings` and `resolve_door_positions` were omitted, leaving walls without openings.  

**Unresolved Cases:**  
- If the deliverable does not require door openings (e.g., a non-residential structure), this step may be unnecessary.  
- Alternative workflows might use `stitch_sheets` or `calibrate_mosaic` to address gaps, but this trajectory’s failure rules out such substitutions for this instance.  

**Citation:**  
Trajectory `R18` (step 6) failed publication due to missing door openings, despite `wall_solids` being present. This confirms that `cut_openings` and `resolve_door_positions` are prerequisites for `complete_model` in this context.  

**Note:** This rule is provisional and applies only to the observed conditions in `FP08`.
