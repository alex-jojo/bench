---
name: dependency-w09-r02
description: |
  Provisional Skill: Form Core When Required Output Is Missing
---

### Provisional Skill: Form Core When Required Output Is Missing

**Observed Conditions**:  
- The target required `output:form_core`, which was **not present** in the starting stock (only `output:treat_core` was available).  
- The `form_core` tool was executed to generate the required output, confirming it is **necessary when the target output is missing**.  
- Inspection validated the presence of `output:form_core` before submission via `finish_work_order`.  

**Supported Rules**:  
1. **Missing Output Dependency**: If the target output is absent in starting stock, the corresponding processing step (e.g., `form_core`) must be executed.  
2. **Submission Validity**: Submission via `finish_work_order` is valid **only after** the required output is confirmed in `available_outputs`.  

**Untested Possibilities**:  
- Whether `form_core` could be skipped if the target output were already present (not tested here).  
- Whether alternative tools (e.g., `treat_core` → `form_core` dependency) could bypass the need for direct `form_core` processing.  

**Evidence-Ruled-Out Cases**:  
- The assumption that `output:form_core` is **always** present in starting stock (contradicted by the initial inspection).  
- The feasibility of completing the work order without executing `form_core` (proven invalid by the trajectory’s success).  

**Notes**:  
- This instance does not confirm `form_core` as a universal requirement, only its necessity here.  
- Alternative dependencies (e.g., deriving `form_core` from other outputs) remain unexplored.
