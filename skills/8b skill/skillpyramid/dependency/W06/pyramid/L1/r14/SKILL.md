---
name: dependency-w06-r14
description: |
  Skill: Assembly Prerequisite Dependency with Direct Tool Execution
---

### Skill: Assembly Prerequisite Dependency with Direct Tool Execution  
**Supported Rule:**  
The `assemble_unit` tool requires the `shape_joint` output as an input, which must be produced before initiating the assembly process. If `shape_joint` is not present in starting_stock, it must be generated first using direct tool execution.  

**Applicability:**  
This rule applies when the target is to produce `output:assemble_unit`, and the starting stock includes `output:activate_joint` and `output:treat_core` but not `output:shape_joint`.  

**Inputs / Expected Context**  
- Starting_stock must contain `output:activate_joint` and `output:treat_core`.  
- `output:shape_joint` may or may not be present.  

**Workflow**  
1. Check if `output:shape_joint` is present in starting_stock.  
2. If missing, execute [reuse skill: direct-tool-execution | when: shape_joint is missing | provides: shape_joint] to produce it.  
3. Proceed to execute `assemble_unit` after ensuring `shape_joint` is available.  
4. Verify completion via `inspect` or terminal success.  

**Verification**  
- Confirm `available_outputs` includes `output:assemble_unit` after execution.  
- Ensure `shape_joint` was produced via direct tool execution if required.  

**Constraints / Guardrails**  
- Only valid when `shape_joint` is missing and its prerequisites are in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit` after `shape_joint`).  

**Output**  
- `output:assemble_unit` after successful execution.
