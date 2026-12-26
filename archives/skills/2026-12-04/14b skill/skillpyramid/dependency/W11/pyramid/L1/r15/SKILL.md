---
name: dependency-w11-r15
description: |
  Provisional Skill: Tuning-Station Output Prerequisites
---

# Provisional Skill: Tuning-Station Output Prerequisites

## Purpose  
Identify why `tune_unit` failed due to missing prerequisites and ensure proper validation before re-attempting execution using the shared validation capability.

## When to Use  
After encountering a "missing_processing_prerequisite" error when trying to execute `tune_unit`, particularly when prior steps have produced outputs like `output:form_core`, `output:assemble_unit`, and `output:shape_joint` but `tune_unit` remains unexecutable.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Observed failure of `tune_unit` with "missing_processing_prerequisite"  
- Prior completion of `treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint`  

## Workflow  
1. Use `inspect` to confirm current `available_outputs` and verify which prerequisites for `tune_unit` are unmet.  
2. [reuse skill: validate-processing-prerequisites | when: before executing `tune_unit` | provides: ensures all prerequisites are explicitly met]  
3. If validation confirms missing dependencies (e.g., `output:calibrate_bench` or a specific sequence requirement), execute the necessary prerequisite steps.  
4. Reinspect to confirm all requirements for `tune_unit` are satisfied before re-attempting execution.  

## Verification  
- Confirm that `inspect` reports all required inputs for `tune_unit` are explicitly listed in `available_outputs` after validation.  
- Ensure no redundant operations are executed, as this would irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not attempt `tune_unit` without explicit confirmation of its prerequisites via `validate-processing-prerequisites`.  
- Avoid repeating prior steps (e.g., `form_core`) if their outputs are already available.  

## Output  
A confirmed state where all prerequisites for `tune_unit` are explicitly met, enabling safe execution without irreversible failure.
