---
name: dependency-w01-r06
description: |
  Produce calibrated fixture output using direct single-output processing via shared atomic skill
---

### Calibrated Fixture Output Workflow  
**Purpose**  
Produce `output:calibrate_bench` by reusing the direct single-output processing pattern for standalone calibration tasks.

**When to Use**  
- Target requires `output:calibrate_bench`  
- No prerequisites are listed in the acceptance rule  
- Starting stock does not contain `output:calibrate_bench`  
- `direct-single-output-processing` skill is available  

**Inputs / Expected Context**  
- Explicit target output `output:calibrate_bench`  
- No pre-existing outputs required for the target  
- Dedicated tool `calibrate_bench` available  
- `direct-single-output-processing` skill accessible  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: target requires single-output | provides: direct tool execution]  
2. Inspect to confirm `output:calibrate_bench` is available via `episode_completed_operations`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:calibrate_bench` appears in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  
- Verify execution path uses the shared `direct-single-output-processing` skill  

**Constraints / Guardrails**  
- Only applicable for single-output targets  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows or dependencies  
- Requires both `direct-single-output-processing` and `calibrate_bench` tools  
- Must have access to the shared atomic skill for execution  

**Output**  
- `output:calibrate_bench` produced by the `calibrate_bench` tool through shared atomic processing
