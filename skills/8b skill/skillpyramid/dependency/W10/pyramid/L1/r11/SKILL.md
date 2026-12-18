---
name: dependency-w10-r11
description: |
  Form Core Using Direct Tool Execution
---

### Form Core Using Direct Tool Execution

**Purpose**  
Produce `output:form_core` by delegating to the standardized direct tool execution capability.

**When to Use**  
When `output:activate_joint` is confirmed in starting_stock and direct execution of `form_core` is required.

**Inputs / Expected Context**  
- `output:activate_joint` must be present in starting_stock.  
- No additional prerequisites required for direct execution.  

**Workflow**  
1. [reuse skill: execute-tool-directly | when: `output:activate_joint` is present | provides: direct execution of `form_core`]  
2. Confirm `output:form_core` is listed in available_outputs after execution.  

**Verification**  
Check that `output:form_core` appears in available_outputs and matches expected results.  

**Constraints / Guardrails**  
- Requires `output:activate_joint` in starting_stock; otherwise, operation fails.  
- Cannot execute if `form_core` requires intermediate steps beyond starting_stock.  

**Output**  
The `output:form_core` produced by the core-forming tool.
