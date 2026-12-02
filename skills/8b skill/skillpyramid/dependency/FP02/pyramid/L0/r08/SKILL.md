---
name: dependency-fp02-r08
description: |
  Skill: **Necessity of Building Floor Slabs for Complete Model**
---

### Skill: **Necessity of Building Floor Slabs for Complete Model**  
**Supported Rule**: The `build_floor_slabs` tool is required to produce the `floor_slabs` output, which is a critical component of the `complete_model` deliverable.  
**Applicability**: This rule applies when the `complete_model` target explicitly includes room floors and walls with door openings. The trajectory for instance `FP02` (trajectory ID R08) failed to include `floor_slabs` in the final inventory, leading to a rejected publication.  

**Observations**:  
- The trajectory completed steps up to `cut_openings` and `walls_with_openings`, but omitted `build_floor_slabs`.  
- The final inventory lacked `floor_slabs`, which is implied by the `starting_stock` and the task’s target ("Deliver the room floors and walls...").  
- The `publish` step was rejected, consistent with missing `floor_slabs`.  

**Unresolved Cases**:  
- **Alternative Explanation**: If `floor_slabs` were not required (e.g., if the model only needed walls), the failure might stem from other missing steps. However, the task explicitly mentions "room floors," ruling out this possibility in this instance.  
- **Untested Possibility**: The `metric_mosaic` or `assembled_plan` might have been insufficient for calibration, but these were already in the starting stock and not flagged as missing.  

**Actionable Insight**: Always verify the presence of `floor_slabs` before publishing when the deliverable includes "room floors." This trajectory demonstrates that omitting this step leads to rejection.
