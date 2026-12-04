---
name: dependency-w12-r12
description: |
  Provisional Skill: Shaped Joint Output Production
---

### Provisional Skill: Shaped Joint Output Production

**Established Rules from Observations:**  
- **Required Sequence:** To produce `output:shape_joint`, the work order must first complete `form_core` (to generate `output:form_core` and `output:treat_core`) and `assemble_unit` (to generate `output:assemble_unit`).  
- **Critical Prerequisite Failure:** Attempting `shape_joint` without prior activation of the joint (`activate_joint`) resulted in irreversible failure (`missing_processing_prerequisite`). This implies `output:activate_joint` is likely a required input for `shape_joint`, though untested in this trajectory.  

**Untested Possibilities:**  
- Whether `output:assemble_unit` alone suffices for `shape_joint`, or if additional steps like `tune_unit` or `package_unit` are required.  
- If `output:treat_core` or `output:form_core` are also prerequisites for `shape_joint` (not ruled out by this evidence).  

**Resolving Ambiguity:**  
The failure at step 4 confirms that `shape_joint` cannot be executed without completing all prior dependencies. However, the exact missing prerequisite (e.g., `activate_joint`, `tune_unit`, or another operation) remains unresolved. Alternative paths involving untested tools (e.g., `tune_unit` or `calibrate_bench`) should be evaluated in future attempts.  

**Preserved Constraints:**  
- Reuse of `output:form_core` and `output:treat_core` from starting_stock is valid.  
- Processing steps are irreversible; repeating `form_core` or `assemble_unit` would scrap the workpiece.  

**Applicability:**  
This skill applies to work orders targeting `output:shape_joint` where starting_stock includes `output:treat_core`. Future tasks should prioritize testing `activate_joint` as a prerequisite for `shape_joint`.
