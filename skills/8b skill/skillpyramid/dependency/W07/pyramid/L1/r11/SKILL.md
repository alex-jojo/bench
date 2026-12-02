---
name: dependency-w07-r11
description: |
  Form core when prerequisites are confirmed via direct tool execution
---

### Form Core Dependency  
**Purpose**  
Execute the `form_core` tool directly when its prerequisites are confirmed, leveraging a reusable direct execution pattern.  

**When to Use**  
When the work order targets `output:form_core` and `inspect` confirms `output:shape_joint` and `output:activate_joint` are available in `available_outputs`.  

**Inputs / Expected Context**  
- `output:shape_joint` and `output:activate_joint` must be present in `available_outputs` (from starting_stock or prior processing).  
- No missing prerequisites for `form_core` execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core prerequisites met | provides: form_core output]  
2. Validate `output:form_core` appears in `available_outputs` after execution.  

**Verification**  
Confirm `output:form_core` is added to `available_outputs` following the tool execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating the operation scraps the workpiece.  
- Requires explicit prerequisite confirmation via `inspect` before execution.  

**Output**  
The `output:form_core` is added to `available_outputs` as specified by the tool's workflow.
