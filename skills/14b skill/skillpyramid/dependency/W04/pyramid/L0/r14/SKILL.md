---
name: dependency-w04-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency

**Observed Rule:**  
To produce the *assembly-station output* (`output:assemble_unit`), the *shaped joint* (`output:shape_joint`) must be completed prior to assembly. This is inferred from the failure of step 6 (`assemble_unit`) in trajectory R14, where `shape_joint` was never executed, and the terminal cause was `missing_processing_prerequisite`.

**Applicability:**  
This rule applies when the target is the *assembly-station output* and the work order requires all prerequisites in the acceptance rule. The evidence rules out completing `assemble_unit` without `shape_joint` in this instance. However, other untested prerequisites (e.g., `tune_unit`, `calibrate_bench`) may also be required, as their inclusion in available outputs did not prevent failure.

**Unresolved Cases:**  
- Whether other prerequisites (e.g., `tune_unit`, `form_core`) are mandatory for `assemble_unit`.  
- Whether `shape_joint` is universally required across all instances or context-dependent.  

**Alternative Explanations Preserved:**  
The failure could stem from missing prerequisites beyond `shape_joint`, or from an incorrect order of operations. This single example cannot confirm or refute other dependencies.  

**Actionable Insight:**  
Always verify that `shape_joint` is completed before attempting `assemble_unit` when targeting the assembly-station output. Reuse available outputs and inspect dependencies via `inspect` if prerequisites are unclear.
