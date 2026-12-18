---
name: dependency-w09-r15
description: |
  Tune Unit Requires Assemble Unit with Direct Tool Execution
---

### Provisional Skill: **Tune Unit Requires Assemble Unit with Direct Tool Execution**
**Purpose**  
Ensure `tune_unit` is executed only after `assemble_unit` is completed, leveraging direct tool execution via reuse.

**When to Use**  
- When `tune_unit` is the target output and `assemble_unit` is confirmed via inspection.  
- When no intermediate steps are required beyond verifying prerequisites.  

**Inputs / Expected Context**  
- `available_outputs` must include `assemble_unit` via prior inspection.  
- The target `output:tune_unit` must be explicitly defined in the work order.  

**Workflow**  
1. **Inspect** the workpiece to confirm `assemble_unit` is completed.  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: direct tool execution]  
3. **Re-inspect** to confirm `output:tune_unit` is available.  
4. **Submit** via `finish_work_order` for local targets.  

**Verification**  
- Confirm `output:tune_unit` is in `available_outputs` after execution.  
- Ensure `assemble_unit` was completed before executing `tune_unit`.  

**Constraints / Guardrails**  
- **Prerequisite Dependency**: Requires `assemble_unit` to be completed first.  
- **Tool-Specific**: Only valid for `tune_unit` when prerequisites are explicitly confirmed.  
- **No Redundancy**: Avoid execution without prior inspection to prevent `missing_processing_prerequisite` failures.  

**Output**  
- `output:tune_unit` produced via direct tool execution after verifying `assemble_unit` completion.
