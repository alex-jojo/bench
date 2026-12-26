---
name: dependency-w08-r11
description: |
  Provisional Skill: **Form Core Requires Treated Core as Prerequisite**
---

### Provisional Skill: **Form Core Requires Treated Core as Prerequisite**

**Observed Conditions:**  
- The attempt to run `form_core` failed with a "missing_processing_prerequisite" error after `shape_joint` was completed.  
- Available outputs before `form_core` included `output:activate_joint` (from starting_stock) and `output:shape_joint` (from prior processing).  
- No `output:treat_core` was present in the starting_stock or available_outputs at the time of the failed `form_core` step.  

**Supported Rule:**  
The evidence establishes that `form_core` requires the `output:treat_core` as a prerequisite. This is inferred because the operation failed despite having `output:activate_joint` and `output:shape_joint`, suggesting the missing input was unrelated to these outputs.  

**Untested Possibility:**  
The failure might instead stem from an untested dependency (e.g., requiring `output:calibrate_bench` or a specific sequence of operations not observed here). However, the evidence directly rules out `form_core` being executable without `output:treat_core`.  

**Alternative Explanations Preserved:**  
- The `form_core` tool might require additional unobserved inputs (e.g., a calibrated fixture).  
- The `treat_core` step could be optional in some contexts, but this case demonstrates its necessity for the target output.  

**Note:** A single example cannot confirm an "always" rule. Further testing is needed to validate whether `treat_core` is universally required for `form_core`.
