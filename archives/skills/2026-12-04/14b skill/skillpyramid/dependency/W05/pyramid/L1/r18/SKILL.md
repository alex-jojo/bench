---
name: dependency-w05-r18
description: |
  Packaging-Station Output Production with Prerequisite Validation
---

# Packaging-Station Output Production with Prerequisite Validation

## Purpose  
Produce the packaging-station output (`output:package_unit`) after validating all required prerequisites to prevent irreversible failures.

## When to Use  
When attempting to execute `package_unit` and needing to confirm that all required inputs (e.g., `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`) are available and validated.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation (`package_unit`)  
- Acceptance rules for `package_unit`  

## Workflow  
1. **[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]** to confirm availability of required inputs.  
2. Ensure all outputs named in the `package_unit` acceptance rule are explicitly listed in `available_outputs`.  
3. Verify compliance with resource limits and order-specific dependencies before attempting `package_unit`.  

## Verification  
- Confirm all required inputs for `package_unit` are in `available_outputs` via `inspect`.  
- Ensure no `missing_processing_prerequisite` errors are reported during validation.  
- Verify that the validation step completes successfully before proceeding to `package_unit`.  

## Constraints / Guardrails  
- Must execute prerequisite validation before attempting `package_unit`.  
- Cannot bypass validation; skipping guarantees failure for `package_unit`.  

## Output  
- Confirmed availability of all required inputs for `package_unit`, ensuring safe execution.
