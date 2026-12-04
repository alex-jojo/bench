---
name: dependency-w05-r16
description: |
  Prerequisite Validation for Tuning-Station Output with Core Formation Dependency Check
---

# Prerequisite Validation for Tuning-Station Output

## Purpose  
Ensure all required inputs for `output:tune_unit` are validated through core-formation prerequisite checks before attempting execution.

## When to Use  
Before executing `tune_unit` when dependencies include core-formation outputs (`form_core`, `treat_core`) or assembly steps requiring prerequisite validation.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation (`tune_unit`)  
- Known dependencies: `form_core`, `treat_core`, `assemble_unit` (indirectly)  

## Workflow  
1. **Inspect** the workpiece to identify available outputs and remaining resources.  
2. **Reuse** the `core-formation-prerequisite-validation` skill to confirm all dependencies for `tune_unit` are met, including indirect requirements like `form_core` → `treat_core`.  
3. **Fail** if validation reveals missing prerequisites (e.g., unexecuted `form_core`, incomplete `treat_core`).  
4. **Proceed** only if the shared validation confirms all dependencies are satisfied.  

## Verification  
- Confirm `core-formation-prerequisite-validation` reports all prerequisites met.  
- Ensure no `missing_processing_prerequisite` errors occur during `tune_unit` execution.  

## Constraints / Guardrails  
- Reuse of `core-formation-prerequisite-validation` is mandatory; skipping validation guarantees failure.  
- Must be executed before `tune_unit` even if intermediate steps (e.g., `shape_joint`) appear complete.  

## Output  
- Confirmation that all prerequisites for `tune_unit` (including core-formation dependencies) are validated through reuse of shared logic.  

[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]
