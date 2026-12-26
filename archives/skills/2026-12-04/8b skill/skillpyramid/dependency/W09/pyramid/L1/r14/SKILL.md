---
name: dependency-w09-r14
description: |
  Provisional Skill: Calibrate Bench Requires Shaped Joint and Treated Core
---

### Provisional Skill: Calibrate Bench Requires Shaped Joint and Treated Core  
**Purpose**  
Execute calibration of the bench, requiring both a shaped joint and a treated core as prerequisites.  

**When to Use**  
- When `calibrate_bench` is required with `shape_joint` and `treat_core` as prerequisites.  
- When ensuring `output:treat_core` is available for downstream processes.  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites for `treat_core` (if applicable).  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  
- `output:shape_joint` must be available for calibration.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: treat_core needed | provides: output:treat_core]  
2. **Verify `output:treat_core` availability** via inspection.  
3. **Proceed with `shape_joint`** if not already completed.  
4. **Execute `calibrate_bench`** after ensuring all prerequisites are met.  
5. **Verify calibration success** via inspection.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after `treat-core-operation`.  
- Ensure `output:shape_joint` is available before `calibrate_bench`.  
- Confirm `calibrate_bench` is recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat_core` after success scraps the workpiece.  
- Prerequisite dependency: `calibrate_bench` requires explicit completion of `treat_core` and `shape_joint`.  
- No implicit prerequisites: Assumes `treat_core` can be applied directly unless restricted by context.  

**Output**  
- `output:treat_core` from core-treatment station.  
- Calibration confirmation via inspection.
