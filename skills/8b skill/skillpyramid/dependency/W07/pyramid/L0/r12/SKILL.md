---
name: dependency-w07-r12
description: |
  Provisional Skill: **Dependency on Preceding Calibration or Activation**
---

### Provisional Skill: **Dependency on Preceding Calibration or Activation**

**Supported Rules:**  
The `shape_joint` tool requires inputs beyond the available `output:treat_core` and `output:form_core` to execute successfully. The failure of `shape_joint` in step 4 establishes that at least one prerequisite is missing, as the available outputs at that time were insufficient to satisfy its requirements.  

**Observations:**  
- The `shape_joint` step failed with a `missing_processing_prerequisite` error, indicating an unmet input requirement.  
- The available outputs before the failure were `output:form_core` (produced in step 2) and `output:treat_core` (from starting stock).  
- The `shape_joint` tool’s description does not explicitly list inputs, but the failure rules out the possibility that it can be executed with only these two outputs.  

**Untested Possibilities:**  
1. The `shape_joint` may require `output:activate_joint` (from `activate_joint`) or `output:calibrate_bench` (from `calibrate_bench`) as additional prerequisites.  
2. Other unobserved dependencies (e.g., `tune_unit` or `assemble_unit`) might also be required, though these are less likely given the direct failure of `shape_joint`.  

**Evidence Rules Out:**  
- The `shape_joint` cannot be executed with only `output:treat_core` and `output:form_core`.  
- No other steps in the trajectory (e.g., `calibrate_bench`, `activate_joint`) were performed before the failure, so their outputs were not available.  

**Alternative Explanations:**  
- The `shape_joint` might require a combination of `output:form_core`, `output:treat_core`, and another output not yet produced (e.g., `calibrate_bench`).  
- The failure could stem from a missing intermediate step (e.g., `tune_unit`) that indirectly enables `shape_joint`.  

**Applicability:**  
This rule applies to any instance where `shape_joint` is used as a deliverable. The skill highlights the necessity of verifying prerequisites before attempting `shape_joint`, as its execution is contingent on inputs not explicitly listed in its description.
