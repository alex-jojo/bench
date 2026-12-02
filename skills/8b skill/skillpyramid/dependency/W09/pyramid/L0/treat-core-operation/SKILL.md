---
name: treat-core-operation
description: |
  Run the core-treatment station to produce the treated core output.
---

### Core-Treatment Operation  
**Purpose**  
Execute the core-treatment process to generate the `output:treat_core` required by multiple workflows.  

**When to Use**  
- When `output:treat_core` is a prerequisite for `form_core` (e.g., in `dependency-w09-r02`).  
- When directly producing `output:treat_core` as a standalone target (e.g., in `dependency-w09-r01`).  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites for `treat_core` (if applicable).  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. **Apply `treat_core` tool** to generate `output:treat_core`.  
2. **Verify output availability** via inspection.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after execution.  
- Ensure the operation is recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat_core` after success scraps the workpiece.  
- No implicit prerequisites: Assumes `treat_core` can be applied directly unless restricted by context.  

**Output**  
- `output:treat_core` produced by the core-treatment station.
