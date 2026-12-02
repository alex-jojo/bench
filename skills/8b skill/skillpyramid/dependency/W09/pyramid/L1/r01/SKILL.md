---
name: dependency-w09-r01
description: |
  Provisional Skill: Direct Treated Core Production using reusable treat-core-operation
---

### Provisional Skill: Direct Treated Core Production  
**Purpose**  
Produce `output:treat_core` as a standalone target using the reusable core-treatment operation.  

**When to Use**  
- When the work order targets `output:treat_core` and starting stock has no prior processing operations.  
- When `output:treat_core` is required as a direct deliverable without intermediate steps.  

**Inputs / Expected Context**  
- Starting stock must contain no prior `output:treat_core` unless explicitly allowed.  
- No prerequisites required for direct treatment operation.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: direct treatment needed | provides: output:treat_core]  
2. Verify output availability via inspection.  
3. Submit the completed `output:treat_core` for delivery acceptance.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after execution.  
- Ensure the operation is recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat_core` after success scraps the workpiece.  
- No implicit prerequisites: Assumes `treat_core` can be applied directly unless restricted by context.  

**Output**  
- `output:treat_core` produced by the core-treatment station through reusable operation.
