---
name: dependency-w05-r14
description: |
  Provisional Skill: Assembly-Station Prerequisites
---

### Provisional Skill: Assembly-Station Prerequisites  
**Supported Rules**:  
- The `assemble_unit` tool requires all outputs in its acceptance rule to be completed.  
- Missing prerequisites (e.g., `shape_joint`, `activate_joint`, or others) cause the tool to fail with a `missing_processing_prerequisite` error.  
- The `inspect` tool confirms completed operations and available outputs, enabling verification of prerequisites.  

**Applicability**:  
This rule applies when the target is to produce `output:assemble_unit`, and the starting stock includes `treat_core` and `form_core` but not other required outputs (e.g., `shape_joint`, `activate_joint`).  

**Unresolved Cases**:  
- The exact prerequisites for `assemble_unit` are not explicitly defined in the tools, leaving ambiguity about whether `shape_joint` or other steps (e.g., `tune_unit`, `package_unit`) are required.  
- The failure in the trajectory could stem from missing inputs (e.g., untested dependency on `shape_joint`) or incomplete resource allocation (e.g., work units).  

**Observations**:  
- The `assemble_unit` step failed after `calibrate_bench` and `activate_joint` were completed, indicating that additional prerequisites (e.g., `shape_joint`) were unmet.  
- The `inspect` tool confirmed available outputs but did not validate all required inputs for `assemble_unit`.  

**Caveats**:  
- A single failure does not establish a universal rule; other trajectories may succeed with different prerequisites.  
- The `treat_core` and `form_core` outputs in the starting stock may or may not be required for `assemble_unit`, depending on the instance’s fixed acceptance rules.
