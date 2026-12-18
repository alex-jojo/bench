---
name: dependency-fp01-r15
description: |
  Skill: **Floor Slabs Require Wall Solids as a Prerequisite**
---

### Skill: **Floor Slabs Require Wall Solids as a Prerequisite**  
**Supported Rules:**  
- **`build_floor_slabs` must be executed after `wall_solids` is produced** to generate the required `floor_slabs` output.  
- **`floor_slabs` is a mandatory deliverable** for the task, and its absence in the final inventory directly caused the publication rejection.  

**Applicability:**  
This rule applies when the target deliverable is `floor_slabs` and the inventory includes `wall_solids` but not `floor_slabs`. The trajectory (R15) demonstrates that omitting `build_floor_slabs` leads to task failure.  

**Unresolved Cases:**  
- **Alternative pathway:** Could `floor_slabs` be generated without `wall_solids` in other contexts? The evidence does not rule this out, as this instance only tests one workflow.  
- **Dependency ambiguity:** If `wall_solids` is not present, is `build_floor_slabs` still required? The trajectory does not address this scenario.  

**Observations:**  
- Step 4 produces `wall_solids`, but `build_floor_slabs` is never invoked.  
- The final inventory lacks `floor_slabs`, confirming it as a required output.  
- The publication rejection explicitly ties to missing `floor_slabs`.  

**Caveat:**  
A single trajectory cannot confirm an "always" rule. Other workflows might bypass `build_floor_slabs` if alternative tools (e.g., `calibrate_mosaic`) indirectly enable floor slab generation.
