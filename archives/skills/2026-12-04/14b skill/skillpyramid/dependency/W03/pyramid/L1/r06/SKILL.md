---
name: dependency-w03-r06
description: |
  Provisional Skill: Calibrate Fixture for Target Output using validated prerequisites
---

### Provisional Skill: Calibrate Fixture for Target Output

**Supported Rule**:  
If the target is to produce the *calibrated fixture output* (`output:calibrate_bench`), then **running `calibrate_bench` directly** is both necessary and sufficient. This is confirmed by the trajectory where:  
- Initial `inspect` showed no prior outputs.  
- `calibrate_bench` was executed, producing the required output.  
- Subsequent `inspect` confirmed the output was available.  
- `finish_work_order` successfully submitted the result.  

**Applicability**:  
This rule applies when the work order explicitly requests `output:calibrate_bench` and prerequisite validation confirms no conflicting operations or missing dependencies. The trajectory shows no prerequisites (e.g., untreated cores or shaped joints) were required for this task.  

**Unresolved Cases**:  
- **Untested possibilities**: Whether other operations (e.g., `tune_unit`, `form_core`) could indirectly contribute to the calibrated fixture output (e.g., via shared resources or parallel processing).  
- **Evidence ruling out**: The trajectory explicitly rejects the need for assembly, packaging, or core-processing steps for this target. Reusing outputs from these steps would not align with the observed success here.  

**Alternative Explanations Preserved**:  
While this example confirms `calibrate_bench` works for this target, it does not rule out scenarios where additional steps (e.g., calibration + tuning) might be required for more complex outputs. The single-example constraint means this rule is provisional and context-dependent.

## Purpose
Execute `calibrate_bench` to produce the calibrated fixture output after delegating prerequisite validation to a shared atomic capability

## When to Use
When the target is explicitly `output:calibrate_bench` and prerequisite validation confirms no conflicting operations or missing dependencies

## Inputs / Expected Context
- Current available_outputs list
- Starting_stock contents
- Episode-completed operations history
- [reuse skill: prerequisite-validation-for-processing-steps | when: before executing calibrate_bench | provides: validation of required dependencies]

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing calibrate_bench | provides: validation of required dependencies]
2. If validation confirms no prerequisites are missing or conflicting, execute `calibrate_bench`
3. Confirm output:calibrate_bench is available via `inspect`
4. Submit result via `finish_work_order`

## Verification
Check availability of output:calibrate_bench in available_outputs after executing `calibrate_bench`

## Constraints / Guardrails
- Prerequisite validation must succeed before executing calibrate_bench
- Processing steps are single-use; repeating calibrate_bench permanently scraps the workpiece
- No dependencies (e.g., treat_core, shape_joint) are required for this target

## Output
Calibrated fixture output (`output:calibrate_bench`)
