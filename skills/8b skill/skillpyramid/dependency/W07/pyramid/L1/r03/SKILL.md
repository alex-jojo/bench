---
name: dependency-w07-r03
description: |
  Produce activated joint using direct tool execution for local target
---

### Provisional Skill: Activated Joint Production  
**Purpose**  
Generate `output:activate_joint` by directly executing the `activate_joint` tool when prerequisites are met, using a shared atomic capability.  

**When to Use**  
When the target is `output:activate_joint` and no intermediate processing is required.  

**Inputs / Expected Context**  
- `available_outputs` contains no prior `output:activate_joint` or prerequisites.  
- No missing prerequisites for `activate_joint` execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: target is output:activate_joint and no prerequisites | provides: direct tool execution]  
2. Submit via `finish_work_order` to complete the task.  

**Verification**  
Check `finish_work_order` accepts `output:activate_joint` as the target.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit prerequisite confirmation (via `inspect`).  

**Output**  
`output:activate_joint` added to `available_outputs`, task completed via `finish_work_order`.
