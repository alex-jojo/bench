---
name: dependency-w08-r13
description: |
  Provisional Skill: Assembly-Unit Prerequisite Dependency
---

### Provisional Skill: Assembly-Unit Prerequisite Dependency  
**Supported Rule**: The `assemble_unit` tool requires **both** the `output:activate_joint` (already present in starting stock) **and** an additional unobserved prerequisite (likely `output:form_core` or `output:calibrate_bench`) to execute successfully.  
**Observations**:  
- `shape_joint` and `treat_core` were completed, but `assemble_unit` failed with a `missing_processing_prerequisite` error.  
- Post-`treat_core`, available outputs included `output:activate_joint`, `output:shape_joint`, and `output:treat_core`, yet `assemble_unit` could not proceed.  
- The terminal cause explicitly states the failure was due to missing prerequisites, ruling out the possibility of completing `assemble_unit` without additional inputs.  

**Untested Possibility**:  
- The unobserved prerequisite might involve `output:form_core` or `output:calibrate_bench`, which were not executed in this trajectory.  
- Alternative explanations (e.g., `output:package_unit` or `output:tune_unit`) are not supported by the evidence.  

**Resolution**:  
This case does not establish an "always" rule for `assemble_unit` dependencies, but it confirms that **at least one** prerequisite beyond `output:activate_joint` is required. Future tasks must verify whether `form_core` or `calibrate_bench` (or other tools) are mandatory for `assemble_unit`.
