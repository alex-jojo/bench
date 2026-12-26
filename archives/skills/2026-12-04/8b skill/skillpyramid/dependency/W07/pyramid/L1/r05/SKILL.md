---
name: dependency-w07-r05
description: |
  Produce assemble_unit output by reusing direct-tool-execution for prerequisite tools
---

### Skill: Assembly-Station Output Production  
**Purpose**  
Produce the `assemble_unit` output by reusing the `direct-tool-execution` skill for prerequisite tools when their prerequisites are met.  

**When to Use**  
When the `assemble_unit` tool requires `form_core`, `treat_core`, `activate_joint`, and `shape_joint` as inputs, and these outputs are available via direct tool execution.  

**Inputs / Expected Context**  
- `available_outputs` must contain `form_core`, `treat_core`, `activate_joint`, and `shape_joint` from starting_stock or prior processing.  
- No missing prerequisites for the `assemble_unit` tool.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core prerequisites are met | provides: treat_core output]  
2. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: form_core output]  
3. [reuse skill: direct-tool-execution | when: activate_joint prerequisites are met | provides: activate_joint output]  
4. [reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint output]  
5. Execute `assemble_unit` using its designated operation.  
6. Use `finish_work_order` to submit the deliverable.  

**Verification**  
Confirm `assemble_unit` appears in `available_outputs` after execution and is accepted as the target.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation of prerequisites via `inspect` before each tool execution.  

**Output**  
The `assemble_unit` output is added to `available_outputs` and accepted as the deliverable.
