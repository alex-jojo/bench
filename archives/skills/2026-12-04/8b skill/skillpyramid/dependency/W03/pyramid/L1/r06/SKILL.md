---
name: dependency-w03-r06
description: |
  Produce calibrated fixture output using direct tool execution
---

### Calibrated Fixture Output Rule  
**Purpose**  
Generate the calibrated fixture output by executing the `calibrate_bench` tool directly when the target is `output:calibrate_bench`.  

**When to Use**  
For work orders requiring the `output:calibrate_bench` target without prerequisite processing.  

**Inputs / Expected Context**  
- Target output: `output:calibrate_bench`  
- No pre-requisite outputs required  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: target is output:calibrate_bench | provides: calibrated fixture output]  
2. Verify output availability via inspection.  

**Verification**  
Confirm `output:calibrate_bench` is available in `available_outputs` after execution.  

**Constraints / Guardrails**  
- No prerequisites allowed; this operation is atomic.  
- Valid only for the `output:calibrate_bench` target.  

**Output**  
`output:calibrate_bench` produced by direct execution of `calibrate_bench`
