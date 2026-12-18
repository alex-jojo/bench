---
name: dependency-w08-r12
description: |
  Provisional Skill: **Shape Joint Requires Prerequisites**
---

### Provisional Skill: **Shape Joint Requires Prerequisites**
**Supported Rules:**  
- The `shape_joint` tool requires unobserved prerequisites not fulfilled in the trajectory (e.g., `activate_joint`, `calibrate_bench`, or other tools).  
- The failure of `shape_joint` (step 4) confirms that at least one prerequisite was missing, as the candidate was voided due to a `missing_processing_prerequisite` error.  

**Observations Establish:**  
- Starting stock included `output:treat_core`, and `form_core` was successfully produced (step 2).  
- `shape_joint` could not proceed (step 4) despite these outputs, indicating additional dependencies.  
- The terminal cause (`missing_processing_prerequisite`) rules out the possibility that `shape_joint` could be executed without further processing.  

**Untested Possibilities:**  
- The exact prerequisite(s) for `shape_joint` remain unresolved (e.g., `activate_joint`, `calibrate_bench`, or other tools).  
- The sequence of operations (e.g., `calibrate_bench` before `shape_joint`) may be critical but unconfirmed.  

**Alternative Explanations Preserved:**  
- The failure might stem from a missing input not explicitly listed in the tool’s description (e.g., `tune_unit` or `assemble_unit`).  
- The `shape_joint` tool could require a combination of outputs (e.g., `form_core` + `treat_core` + another output) not yet fulfilled.  

**Applicability:**  
This skill applies to any instance where `shape_joint` is attempted without verifying its prerequisites. It highlights the need to infer dependencies from failure states rather than assuming tool independence.
