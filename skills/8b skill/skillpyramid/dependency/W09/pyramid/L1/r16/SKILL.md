---
name: dependency-w09-r16
description: |
  Provisional Skill: Calibration as a Prerequisite for Tuning with Core Treatment
---

### Provisional Skill: Calibration as a Prerequisite for Tuning with Core Treatment  
**Purpose**  
Ensure **calibrate_bench** is executed before **tune_unit** to satisfy the processing prerequisite for the tuning-station output, while incorporating core treatment as a required prerequisite.  

**When to Use**  
- When `output:treat_core` is a prerequisite for `calibrate_bench` or `tune_unit`.  
- When `tune_unit` requires a calibrated fixture and the workpiece lacks `output:treat_core` in starting stock.  

**Inputs / Expected Context**  
- Starting stock must include `output:treat_core` (produced by `treat-core-operation`) or allow its generation via `treat-core-operation`.  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: `output:treat_core` is missing | provides: `output:treat_core`]  
2. **Apply `calibrate_bench` tool** to generate `output:calibrate_bench`.  
3. **Apply `tune_unit` tool** using `output:calibrate_bench` as input.  
4. **Verify outputs** via inspection.  

**Verification**  
- Confirm `output:treat_core` and `output:calibrate_bench` are in `available_outputs` after execution.  
- Ensure `tune_unit` is executed after `calibrate_bench` and `treat-core-operation`.  
- Validate `episode_completed_operations` includes all steps.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat-core-operation` or `calibrate_bench` after success scraps the workpiece.  
- Prerequisite dependency: `treat-core-operation` must complete before `calibrate_bench` if `output:treat_core` is missing.  
- No implicit prerequisites: Assumes `treat-core-operation` can be applied directly unless restricted by context.  

**Output**  
- `output:treat_core` (from `treat-core-operation`)  
- `output:calibrate_bench`  
- `output:tune_unit` (if successfully executed)
