---
name: dependency-w07-r02
description: |
  Provisional Skill: Form Core Output Production
---

### Provisional Skill: Form Core Output Production

**Supported Rule:**  
To produce the `output:form_core` target, execute the `form_core` tool if it is not already present in the starting stock. Confirm availability via inspection and submit using `finish_work_order` once the required output is available.

**Applicability:**  
- **Observed Conditions:**  
  - The starting stock included `output:treat_core` but not `output:form_core`.  
  - The `form_core` tool was executed, producing the required output.  
  - Inspection confirmed `output:form_core` was available, enabling successful submission.  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether other prerequisites (e.g., `calibrate_bench`, `tune_unit`) are indirectly required for `form_core` in other contexts.  
  - Whether `output:treat_core` could be a prerequisite for `form_core` in alternate configurations (not required here).  

**Evidence-Ruled-Out Cases:**  
- The presence of `output:treat_core` in the starting stock does **not** imply it is required for `output:form_core` in this instance.  
- Repeating `form_core` or other operations after successful completion would scrap the workpiece, as confirmed by the "single-use processing" rule.  

**Alternative Explanations Preserved:**  
- The trajectory does not rule out dependencies on untested tools (e.g., `calibrate_bench`) for `form_core` in different scenarios.  
- The `treat_core` output may be part of a separate workflow or unrelated to this task.  

**Action Plan:**  
1. Inspect to verify availability of `output:form_core`.  
2. If missing, execute `form_core` (costs 1 work unit).  
3. Reinspect to confirm output availability.  
4. Submit via `finish_work_order` when the target is met.  

**Note:** A single trajectory cannot establish universal rules (e.g., "always" or "never" dependencies). This skill is context-specific to the observed conditions.
