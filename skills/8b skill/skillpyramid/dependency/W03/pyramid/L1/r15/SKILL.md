---
name: dependency-w03-r15
description: |
  Skill: Tuning-Station Output Production with Direct Tool Execution
---

### Skill: Tuning-Station Output Production with Direct Tool Execution  
**Purpose**  
Produce the `output:tune_unit` by executing the `tune_unit` tool directly after ensuring all prerequisites are met.  

**When to Use**  
For tasks requiring the `tune_unit` tool to generate its target output, after completing all necessary prior steps.  

**Inputs / Expected Context**  
- All prerequisite outputs (e.g., `assemble_unit`, `form_core`, `treat_core`)  
- Optional unlisted dependencies (e.g., `calibrate_bench`)  
- No pre-requisite outputs required for the direct tool execution  

**Workflow**  
1. Confirm completion of all prerequisite outputs (`assemble_unit`, `form_core`, `treat_core`) and optional dependencies (`calibrate_bench`).  
2. [reuse skill: direct-tool-execution | when: execute tune_unit directly | provides: output:tune_unit]  
3. Verify `output:tune_unit` availability via inspection.  

**Verification**  
Confirm `output:tune_unit` is available in `available_outputs` after executing the tool.  

**Constraints / Guardrails**  
- Requires all listed prerequisites to be completed before direct execution.  
- No additional prerequisites allowed for the direct tool execution step.  
- Must ensure unlisted dependencies (e.g., `calibrate_bench`) are fulfilled.  

**Output**  
The target output of the `tune_unit` tool: `output:tune_unit`
