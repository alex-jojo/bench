---
name: dependency-w10-r03
description: |
  Direct Output Activation for Local Orders using execute-tool-directly
---

### Provisional Skill: Direct Output Activation for Local Orders  
**Supported Rules:**  
1. [reuse skill: execute-tool-directly | when: prerequisite in starting_stock | provides: direct tool execution]  
2. Inspect to confirm the output is available in `available_outputs` and the operation is logged in `episode_completed_operations`.  
3. Submit using `finish_work_order` to end the order.  

**Applicability:**  
- Valid when the target output is explicitly producible by a single tool (no intermediate steps or dependencies).  
- Requires no prior processing steps (as seen in `starting_stock` with no listed operations).  

**Inputs / Expected Context**  
- The prerequisite output must be present in `starting_stock`.  
- The target output is the direct result of the tool's execution.  

**Workflow**  
1. Confirm the prerequisite is available in `starting_stock`.  
2. Execute the specified tool via [reuse skill: execute-tool-directly | when: prerequisite in starting_stock | provides: direct tool execution].  
3. Verify the tool's output is available in `available_outputs`.  

**Verification**  
Check that the tool's output is listed in `available_outputs` after execution.  

**Constraints / Guardrails**  
- The prerequisite must be present in `starting_stock`; otherwise, this operation is invalid.  
- This operation cannot be used if the tool's execution requires additional steps or prerequisites beyond `starting_stock`.  

**Output**  
The output produced by the executed tool.
