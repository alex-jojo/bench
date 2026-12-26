---
name: dependency-w01-r16
description: |
  Produce `output:tune_unit` by leveraging direct single-output processing with calibration prerequisite
---

### Provisional Skill: Tuning-Station Output Dependency with Reuse  
**Purpose**  
Produce `output:tune_unit` by leveraging the direct single-output processing skill when calibration prerequisite is missing.  

**When to Use**  
- Target requires `output:tune_unit`  
- `output:calibrate_bench` is not pre-existing in starting stock  
- `output:assemble_unit` is already available  
- No other unconfirmed dependencies exist  

**Inputs / Expected Context**  
- `output:assemble_unit` (prerequisite)  
- Missing `output:calibrate_bench` (trigger for direct processing)  
- Dedicated tool `tune_unit` available  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: `output:tune_unit` is target | provides: direct tool execution]  
2. Inspect to confirm `output:tune_unit` is available via `episode_completed_operations`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:tune_unit` appears in `available_outputs`  
- Ensure `output:calibrate_bench` was missing (as per failure evidence)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable when `output:calibrate_bench` is missing  
- Fails if multiple outputs are required or prerequisites are unmet  
- Does not handle implicit dependencies on `output:treat_core`/`output:form_core`  

**Output**  
- `output:tune_unit` produced via direct tool execution
