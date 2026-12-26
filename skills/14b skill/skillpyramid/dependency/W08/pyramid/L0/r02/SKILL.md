---
name: dependency-w08-r02
description: |
  Provisional Skill: Form Core Output Dependency
---

### Provisional Skill: Form Core Output Dependency

**Supported Rule:**  
To produce the `output:form_core`, the `form_core` tool must be executed **after** the `output:treat_core` is present in the workpiece. This step is required when the target explicitly demands `output:form_core` and it is not already in the starting stock.

**Applicability:**  
- **Observed Conditions:** The trajectory confirms that `output:treat_core` was present initially, and executing `form_core` added `output:form_core` to available outputs. This fulfilled the target requirement.  
- **Resource Cost:** Consumed 1 work unit and 1 call.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `output:form_core` be generated via an alternative pathway (e.g., bypassing `output:treat_core`)? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case:** The formed core was not pre-existing in the starting stock, so no prior step could have fulfilled the target without `form_core`. Repeating `form_core` would scrap the workpiece.  

**Alternative Explanations Preserved:**  
- The dependency on `output:treat_core` is inferred from the starting stock and the successful execution of `form_core`, but the exact input requirements of `form_core` are not explicitly documented in the tool's description.  
- The order of operations (e.g., inspecting before/after `form_core`) is valid but not proven to be minimal in all contexts.  

**Note:** This rule applies only to this instance’s target and starting conditions. A single example cannot confirm universal dependencies.
