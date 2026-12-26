---
name: dependency-w05-r15
description: |
  Provisional Skill: **Calibrate Bench After Assembling Unit** with prerequisite validation
---

# Calibrate Bench After Assembling Unit  

## Purpose  
Ensure the fixture calibration step (`calibrate_bench`) is only executed after verifying prerequisites for core formation and assembly operations.  

## When to Use  
When attempting `calibrate_bench` after steps like `activate_joint`, `shape_joint`, or `treat_core`, but before `assemble_unit` has been completed.  

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation (`calibrate_bench`)  
- Acceptance rules for `calibrate_bench`  

## Workflow  
1. **Inspect** the workpiece to confirm availability of all required inputs for `calibrate_bench`.  
2. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
3. **Fail** if validation confirms missing prerequisites, preventing execution of `calibrate_bench` to avoid scrapping the workpiece.  
4. **Proceed** only if validation confirms all prerequisites are satisfied.  

## Verification  
- Confirm that [core-formation-prerequisite-validation](#core-formation-prerequisite-validation) explicitly lists `assemble_unit` as a required prerequisite for `calibrate_bench`.  
- Ensure no `missing_processing_prerequisite` errors occur during `calibrate_bench`.  

## Constraints / Guardrails  
- Cannot bypass prerequisite validation; skipping it guarantees failure for `calibrate_bench`.  
- Must execute validation before any `calibrate_bench` attempt, even if other steps like `activate_joint` have been completed.  

## Output  
- Confirmation that `assemble_unit` (or other required prerequisites) are validated and available, enabling safe execution of `calibrate_bench`.
