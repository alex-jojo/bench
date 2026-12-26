---
name: dependency-w03-r02
description: |
  Formed Core Production via Direct Tool Execution
---

### Formed Core Production via Direct Tool Execution  
**Purpose**  
Produce `output:form_core` by directly executing the `form_core` tool when `output:treat_core` is available in starting_stock, using a reusable direct execution capability.

**When to Use**  
For work orders requiring direct formation of a core when `output:treat_core` is pre-existing in starting_stock and no prior processing steps are needed.

**Inputs / Expected Context**  
- `output:treat_core` must be present in starting_stock  
- No pre-requisite outputs required beyond starting_stock  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: execute form_core | provides: direct tool output]  
2. Inspect available_outputs to confirm `output:form_core` is produced  
3. Submit work order using `finish_work_order` once verification is complete  

**Verification**  
Confirm `output:form_core` appears in `available_outputs` after execution.  
Validate inspection reports show successful tool execution.  

**Constraints / Guardrails**  
- Requires `output:treat_core` in starting_stock  
- No prerequisites allowed; this operation is atomic  
- Only valid when `form_core` tool is directly applicable  

**Output**  
`output:form_core` produced via direct tool execution
