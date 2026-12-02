---
name: dependency-w07-r13
description: |
  Provisional Skill: Assembly-Unit Prerequisites with Direct Tool Execution
---

### Provisional Skill: Assembly-Unit Prerequisites with Direct Tool Execution  
**Purpose**  
Ensure `assemble_unit` can execute when its direct prerequisites are met, leveraging reusable tool execution patterns.  

**When to Use**  
For work orders targeting `output:assemble_unit` where `output:activate_joint` and `output:shape_joint` are available in `available_outputs`.  

**Inputs / Expected Context**  
- `output:activate_joint` and `output:shape_joint` must be present in `available_outputs`.  
- No missing prerequisites for `assemble_unit` (e.g., `form_core`, `calibrate_bench`, or `treat_core` are optional or already fulfilled).  

**Workflow**  
1. Confirm `output:activate_joint` and `output:shape_joint` are in `available_outputs` via `inspect`.  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: direct tool execution]  
3. Validate `output:assemble_unit` appears in `available_outputs` post-execution.  

**Verification**  
Check `output:assemble_unit` is added to `available_outputs` after execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation of prerequisites (e.g., via `inspect`).  
- Other prerequisites (e.g., `form_core`, `calibrate_bench`) may still be required for full workflow.  

**Output**  
`output:assemble_unit` is added to `available_outputs` if prerequisites are met.
