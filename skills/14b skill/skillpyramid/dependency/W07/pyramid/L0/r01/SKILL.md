---
name: dependency-w07-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
The `treat_core` operation directly produces the required `output:treat_core` when the workpiece starts with no prior processing. This satisfies the target "Produce the treated core output" without needing intermediate steps like `form_core` or `assemble_unit`.

**Applicability**:  
- **Observed Conditions**: Starting stock had no listed processing operations.  
- **Confirmed Steps**: `inspect` → `treat_core` → `inspect` → `finish_work_order` completed the task successfully.  
- **Resource Use**: Consumed 1 work unit (from 24 → 23) and 4 calls (optimal minimum was 2, but efficiency was 0.5 due to inspections).

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No need for `form_core` (core-forming) or `calibrate_bench` (fixture calibration) in this scenario, as they were not used and the task succeeded.  
- **Untested**: Whether other dependencies (e.g., `shape_joint`, `tune_unit`) could be prerequisites if starting stock had different initial states. This example does not confirm or deny their necessity in other contexts.

**Alternative Explanations**:  
The success might depend on the starting stock’s implicit properties (e.g., pre-formed core). If starting stock required prior shaping or assembly, this rule might not apply. However, the evidence here confirms direct treatment suffices for this specific case.
