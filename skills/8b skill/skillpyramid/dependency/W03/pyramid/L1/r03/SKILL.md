---
name: dependency-w03-r03
description: |
  Activated Joint Production using direct tool execution
---

### Activated Joint Production  
**Purpose**  
Produce the activated joint output by directly executing the `activate_joint` tool and completing the work order.

**When to Use**  
For work orders targeting `output:activate_joint` with no prerequisites, using the direct-tool-execution mechanism.

**Inputs / Expected Context**  
- A work order requiring `output:activate_joint`  
- No pre-requisite outputs required  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: activate_joint | provides: output:activate_joint]  
2. Inspect `available_outputs` to confirm `output:activate_joint` is present.  
3. Submit using `finish_work_order` to complete the work order.  

**Verification**  
Confirm `output:activate_joint` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- No prerequisites allowed; this operation is atomic.  
- Only valid tools with direct output generation (like `activate_joint`) are supported.  

**Output**  
The completed `output:activate_joint` ready for submission via `finish_work_order`
