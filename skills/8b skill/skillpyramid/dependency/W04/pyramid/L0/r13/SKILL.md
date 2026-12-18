---
name: dependency-w04-r13
description: |
  Provisional Skill: `shape_joint_requires_activate_joint`
---

### Provisional Skill: `shape_joint_requires_activate_joint`  
**Supported Rules**:  
- To produce `output:shape_joint`, the `activate_joint` operation must be completed first.  
- The `shape_joint` tool requires the `output:activate_joint` as a prerequisite.  

**Observations**:  
- The trajectory failed at step 5 when attempting `shape_joint`, citing a `missing_processing_prerequisite`.  
- Prior steps included `treat_core`, `calibrate_bench`, `tune_unit`, and `form_core`, but not `activate_joint`.  
- The `shape_joint` tool’s failure aligns with the hypothesis that `activate_joint` is a required input.  

**Unresolved Cases**:  
- The evidence does not explicitly state the prerequisites for `shape_joint`, so this inference is untested.  
- Alternative explanations (e.g., needing `form_core` or `calibrate_bench` directly) are not ruled out by the data.  

**Applicability**:  
- This rule applies only if `activate_joint` is confirmed as a prerequisite in the instance’s fixed rules.  
- Independent operations like `treat_core` or `calibrate_bench` may still be valid but are not required for this specific skill.  

**Caveats**:  
- A single failure does not confirm an "always" rule; further testing is needed.  
- The `shape_joint` tool might have other undetected prerequisites.
