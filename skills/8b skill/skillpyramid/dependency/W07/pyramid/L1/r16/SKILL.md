---
name: dependency-w07-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency with Direct Execution
---

### Provisional Skill: Tuning-Station Output Dependency with Direct Execution  
**Purpose**  
Ensure prerequisites for `tune_unit` are met by leveraging direct tool execution for required outputs.  

**When to Use**  
When `tune_unit` requires `calibrate_bench` and `assemble_unit` as prerequisites, and those outputs can be directly produced via tools with no intermediate steps.  

**Inputs / Expected Context**  
- `available_outputs` must include `calibrate_bench` and `assemble_unit` (from starting_stock or prior processing).  
- No missing prerequisites for `tune_unit`.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: tool output]  
2. Execute `tune_unit` after confirming prerequisites.  

**Verification**  
Confirm `tune_unit` output is available in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation of prerequisites (via `inspect` and `direct-tool-execution`).  

**Output**  
`tune_unit` output is available for subsequent steps.
