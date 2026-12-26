---
name: prerequisite-for-calibrate-bench
description: |
  Ensure `calibrate_bench` can execute by verifying and executing its prerequisite `assemble_unit` via direct tool execution
---

### Provisional Skill: Prerequisite for `calibrate_bench`  
**Purpose**  
Ensure `calibrate_bench` can execute by verifying and executing its prerequisite `assemble_unit` via direct tool execution.  

**When to Use**  
When `calibrate_bench` requires `assemble_unit` as a prerequisite, and its prerequisites are met.  

**Inputs / Expected Context**  
- `assemble_unit` must be executable (prerequisites met).  
- `inspect` confirms `assemble_unit` is ready for direct execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `assemble_unit` prerequisites are met | provides: direct execution of `assemble_unit`]  
2. Validate `assemble_unit` output appears in `available_outputs`.  
3. Proceed to `calibrate_bench` execution.  

**Verification**  
Confirm `assemble_unit` output is in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires explicit prerequisite confirmation via `inspect`.  
- Processing is single-use; repeating a completed operation scraps the workpiece.  

**Output**  
`output:calibrate_bench` becomes available after `assemble_unit` is successfully executed.
