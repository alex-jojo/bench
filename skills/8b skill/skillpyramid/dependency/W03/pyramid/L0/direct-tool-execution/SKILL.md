---
name: direct-tool-execution
description: |
  Execute a single tool directly to produce its target output without prerequisites
---

### Direct Tool Execution
**Purpose**  
Run a specified tool to generate its designated output in a single step, bypassing any prerequisite processing.

**When to Use**  
For tasks requiring immediate tool application to fulfill a target output, with no prior steps or dependencies.

**Inputs / Expected Context**  
- A valid tool name (e.g., `treat_core`, `activate_joint`, `calibrate_bench`)  
- No pre-requisite outputs required  

**Workflow**  
1. Execute the specified tool to produce its target output.  
2. Verify output availability via inspection.  

**Verification**  
Confirm the tool's output (e.g., `output:treat_core`, `output:activate_joint`, `output:calibrate_bench`) is available in `available_outputs`.

**Constraints / Guardrails**  
- No prerequisites are allowed; this operation is atomic.  
- Only tools with direct output generation (no intermediate steps) are valid.  

**Output**  
The target output of the executed tool (e.g., `output:treat_core`, `output:activate_joint`, `output:calibrate_bench`)

[reuse skill: direct-tool-execution | when: direct tool execution required | provides: atomic tool invocation]
