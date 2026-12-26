---
name: dependency-w07-r16
description: |
  Provisional Skill: Assemble Unit Prerequisite for Tune Unit
---

### Provisional Skill: Assemble Unit Prerequisite for Tune Unit

**Observed Conditions:**  
In this instance, the attempt to execute `tune_unit` failed with a "missing_processing_prerequisite" error after completing `activate_joint`, `shape_joint`, and `form_core`. At this point, the available outputs included `output:treat_core` (from starting_stock) and the results of the three executed steps, but **`assemble_unit` had not been completed**. This suggests that `assemble_unit` is a required prerequisite for `tune_unit` in this workflow.

**Supported Rule:**  
To produce `output:tune_unit`, the `assemble_unit` operation must be completed first. This is inferred from the failure to execute `tune_unit` without it, despite other intermediate steps being available.

**Unresolved Cases:**  
- The exact input dependencies for `tune_unit` are not explicitly defined in the tool descriptions.  
- Alternative explanations (e.g., missing `package_unit`, `calibrate_bench`, or other dependencies) cannot be ruled out without further evidence.  

**Actionable Insight:**  
When targeting `output:tune_unit`, prioritize completing `assemble_unit` before attempting `tune_unit`, based on this observed failure. Reordering steps to include `assemble_unit` may resolve the prerequisite issue.
