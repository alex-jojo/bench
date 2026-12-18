---
name: dependency-w02-r06
description: |
  Provisional Skill: Calibrated Fixture Production Rule
---

### Provisional Skill: Calibrated Fixture Production Rule  
**Supported Rule**: If the work order target is to produce `output:calibrate_bench`, then the `calibrate_bench` tool must be executed directly, as it is the sole tool that generates this output. This is confirmed by the trajectory where `calibrate_bench` was applied, resulting in the required output and successful submission.  

**Observations**:  
- The initial state had no prior processing (`starting_stock` was empty).  
- `calibrate_bench` was executed in step 2, producing `output:calibrate_bench` (confirmed by `available_outputs` in step 3).  
- Submission via `finish_work_order` accepted the output, fulfilling the target.  

**Unresolved Cases**:  
- **Alternative Paths**: If the target were different (e.g., a product requiring assembly or packaging), other tools (e.g., `assemble_unit`, `package_unit`) might be required. This trajectory does not rule out such possibilities for other targets.  
- **Redundancy**: The example uses `inspect` twice, but the rule does not specify whether inspections are always necessary for validation.  

**Exclusions**:  
- The evidence **rules out** the possibility that `calibrate_bench` could be bypassed or substituted by other tools for this specific target.  
- It **does not establish** a universal rule that `calibrate_bench` is required for all targets, as this case is isolated.  

This skill applies only to the scenario where the target explicitly requires `output:calibrate_bench`.
