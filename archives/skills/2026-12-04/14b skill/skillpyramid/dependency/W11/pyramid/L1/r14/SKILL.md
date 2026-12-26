---
name: dependency-w11-r14
description: |
  Calibration Prerequisites with Prerequisite Validation
---

# Calibration Prerequisites with Prerequisite Validation

## Purpose  
Delegate prerequisite validation for `calibrate_bench` execution using the shared `validate-processing-prerequisites` skill to ensure safe and correct calibration.

## When to Use  
Before executing `calibrate_bench` when dependencies may be unmet despite seemingly complete outputs (e.g., `treat_core`, `assemble_unit`, `activate_joint`).

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Known dependencies for `calibrate_bench` (e.g., specific assembly states, untreated core, or component configurations)  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before calibrate_bench | provides: validate prerequisites for calibration]  
2. If validation confirms all required inputs for `calibrate_bench` are met:  
   - Proceed with `calibrate_bench` execution.  
3. If validation identifies missing prerequisites:  
   - Investigate untested dependencies (e.g., `output:package_unit`, `output:tune_unit`, or sequence-specific requirements).  

## Verification  
- Confirm `validate-processing-prerequisites` confirms all required inputs for `calibrate_bench` are explicitly listed in `available_outputs`.  
- Ensure no redundant operations are executed that could irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not execute `calibrate_bench` without explicit confirmation from `validate-processing-prerequisites`.  
- Avoid repeating prior operations (e.g., `form_core`, `assemble_unit`) as this will scrap the workpiece.  
- The reuse reference [validate-processing-prerequisites] must be invoked before any calibration attempt.  

## Output  
A confirmed state where all prerequisites for `calibrate_bench` are validated and met, enabling safe calibration execution.
