---
name: dependency-w07-r01
description: |
  Produce treated core directly using shared tool execution for treat_core target
---

### Skill: Direct Treated Core Production  
**Purpose**  
Produce a treated core directly using the shared tool execution capability when prerequisites are met.  

**When to Use**  
When the work order explicitly requires only `output:treat_core` and no additional outputs (e.g., `form_core` or `calibrate_bench`) are needed for acceptance.  

**Inputs / Expected Context**  
- The `treat_core` tool’s prerequisites must be confirmed via `inspect`.  
- No missing dependencies for direct execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: target is output:treat_core | provides: direct tool execution]  
2. Validate `output:treat_core` appears in `available_outputs` after execution.  

**Verification**  
Confirm `output:treat_core` is added to `available_outputs` and the work order completes successfully.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit prerequisite confirmation (e.g., via `inspect`).  

**Output**  
`output:treat_core` is added to `available_outputs` for delivery acceptance.  

**Applicability**  
Valid when the work order explicitly requires only `output:treat_core` and no additional outputs (e.g., `form_core` or `calibrate_bench`) are needed for acceptance.
