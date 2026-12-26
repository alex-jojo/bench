---
name: dependency-w09-r16
description: |
  Provisional Skill: **Calibrate Fixture Before Tuning**
---

### Provisional Skill: **Calibrate Fixture Before Tuning**

**Observed Conditions:**  
- The trajectory successfully executed `form_core`, `assemble_unit`, and `shape_joint`, producing their respective outputs.  
- The `tune_unit` step failed with a **missing_processing_prerequisite**, indicating an unmet input requirement.  
- The `calibrate_bench` tool was never invoked, and its output (`output:calibrate_bench`) was absent from available_outputs at the time of `tune_unit` execution.  

**Supported Rules:**  
- The `tune_unit` tool requires **`output:calibrate_bench`** as a prerequisite (implied by the failure to execute `tune_unit` without it).  
- Independent operations (e.g., `form_core`, `assemble_unit`, `shape_joint`) can be reordered but must satisfy dependencies for downstream tools.  

**Unresolved Cases:**  
- The exact input requirements for `tune_unit` are not explicitly documented in the tool descriptions.  
- Alternative explanations (e.g., `tune_unit` requiring `output:package_unit` or other untested prerequisites) remain possible but are ruled out by the observed failure.  

**Actionable Insight:**  
To produce `output:tune_unit`, **`calibrate_bench` must be executed first** to generate `output:calibrate_bench`. The evidence confirms this step was missing, while other operations were valid but insufficient.
