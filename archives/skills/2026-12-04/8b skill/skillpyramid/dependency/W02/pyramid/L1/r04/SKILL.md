---
name: dependency-w02-r04
description: |
  Skill: Direct Shaping from Activated Joint with Sequential Validation
---

### Skill: Direct Shaping from Activated Joint with Sequential Validation  
**Supported Rules**:  
- [reuse skill: sequential-prerequisite-validation | when: validate_prerequisites | provides: dependency_enforcement]  
- If `output:activate_joint` is present in starting_stock, the `shape_joint` tool can be applied directly to produce `output:shape_joint` without requiring prior calibration or core-forming steps.  
- Inspection after shaping confirms the output is available for submission.  
- Submission via `finish_work_order` is valid when the target output (`output:shape_joint`) is achieved.  

**Applicability**:  
This rule applies specifically to work orders where the starting_stock includes `output:activate_joint` and the target is `output:shape_joint`. It assumes no additional dependencies (e.g., calibration or core treatment) are required for shaping.  

**Unresolved Cases**:  
- If `output:activate_joint` is absent, alternative steps (e.g., activating the joint via `activate_joint` tool) may be necessary.  
- If the target requires intermediate steps (e.g., assembly or packaging), this rule does not apply.  

**Evidence**:  
The trajectory confirms that `shape_joint` succeeded when `output:activate_joint` was already present, and submission was accepted without further processing. This validates the rule for this instance but does not generalize to all scenarios.
