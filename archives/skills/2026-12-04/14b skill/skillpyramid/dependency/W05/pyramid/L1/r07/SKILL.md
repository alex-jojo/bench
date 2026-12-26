---
name: dependency-w05-r07
description: |
  Provisional Skill: Tuning-Station Output Production with Prerequisite Validation
---

# Provisional Skill: Tuning-Station Output Production with Prerequisite Validation

## Purpose  
Produce the `output:tune_unit` (tuning-station output) by executing the sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit`, with prerequisite validation for each operation to prevent irreversible failures.

## When to Use  
When executing the `tune_unit` operation, ensuring all intermediate steps (`shape_joint`, `assemble_unit`, `calibrate_bench`) have validated prerequisites through the shared `core-formation-prerequisite-validation` skill.

## Inputs / Expected Context  
- Starting stock including `output:activate_joint`, `output:form_core`, and `output:treat_core` (not used in this path)  
- Required inputs for `tune_unit`: outputs from `assemble_unit`, `calibrate_bench`, and `shape_joint`  
- Access to the `core-formation-prerequisite-validation` skill for validation checks  

## Workflow  
1. **[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]** to confirm inputs for `shape_joint`.  
2. Execute `shape_joint`.  
3. **[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]** to confirm inputs for `assemble_unit`.  
4. Execute `assemble_unit`.  
5. **[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]** to confirm inputs for `calibrate_bench`.  
6. Execute `calibrate_bench`.  
7. Execute `tune_unit`.  
8. Submit via `finish_work_order`.

## Verification  
- Confirm all prerequisite checks via `core-formation-prerequisite-validation` complete successfully before each operation.  
- Ensure `output:tune_unit` is generated and `finish_work_order` succeeds without errors.  
- Verify no `missing_processing_prerequisite` errors occur during execution.  

## Constraints / Guardrails  
- Prerequisite validation must occur before each operation; skipping validation guarantees failure.  
- Reordering steps (e.g., `calibrate_bench` before `assemble_unit`) is untested and may fail.  

## Output  
- `output:tune_unit` (tuning-station output) successfully generated and submitted via `finish_work_order`.
