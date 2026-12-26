---
name: dependency-w05-r02
description: |
  Provisional Skill: Form Core Output Dependency
---

### Provisional Skill: Form Core Output Dependency

**Supported Rule**:  
If the *treated core output* (`output:treat_core`) is present in the starting stock, then applying the `form_core` tool will produce the *formed core output* (`output:form_core`), satisfying the target for this work order.

**Applicability**:  
- Observed in this instance: The starting stock included `output:treat_core`, and running `form_core` directly generated the required `output:form_core` without additional prerequisites.  
- The `form_core` tool’s input requirements are not explicitly listed, but the presence of `output:treat_core` in the starting stock and its reuse as a prerequisite suggests it may be a required input for this tool in this context.  

**Unresolved Cases**:  
- **Untested Possibility**: The `form_core` tool might require other inputs (not present in this case) in other scenarios. The evidence here does not confirm or deny this.  
- **Evidence Rules Out**: The need to calibrate the bench (`calibrate_bench`) or shape/activate joints (`shape_joint`, `activate_joint`) for this specific target, as those operations were not required to complete the task.  

**Alternative Explanations**:  
- The `form_core` tool might have no input requirements, and the presence of `output:treat_core` was coincidental. However, this is not supported by the explicit instructions, which state that all tools require their inputs.  
- The `form_core` tool might have required `output:treat_core` as input, but this dependency is inferred from the starting stock and successful execution, not from explicit tool definitions.  

**Preservation of Scope**:  
This rule applies only to the specific goal of producing `output:form_core` when `output:treat_core` is already present. It does not generalize to other tools or targets.
