---
name: core-formation-prerequisite-validation
description: |
  Validate prerequisites for core operations before execution
---

# Core Formation Prerequisite Validation

## Purpose  
Ensure all required inputs for a core operation are available and valid before proceeding to prevent irreversible failures.

## When to Use  
Before executing any core operation (e.g., `treat_core`, `form_core`, `shape_joint`, `assemble_unit`) that requires prerequisite validation.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation (e.g., `treat_core`, `form_core`)  
- Acceptance rules for the target operation  

## Workflow  
[reuse skill: core-formation-prerequisite-validation | when: prerequisite validation needed | provides: confirmed input availability]
1. **Inspect** the workpiece to confirm availability of all required inputs for the target operation.  
2. **Check** that all required outputs from the starting stock or previously completed operations are explicitly listed in `available_outputs`.  
3. **Validate** that no missing prerequisites exist (e.g., unprocessed dependencies, unmet acceptance rules).  

## Verification  
- Confirm that all required inputs for the target operation are explicitly listed in `available_outputs` via `inspect`.  
- Ensure no `missing_processing_prerequisite` errors are reported during validation.  
- Verify that the validation step completes without errors before proceeding to the target operation.  

## Constraints / Guardrails  
- Must be executed before any core operation that relies on unverified prerequisites.  
- Cannot be bypassed; skipping validation guarantees failure for dependent operations.  

## Output  
- Confirmed availability of all required inputs for the target operation, ensuring safe execution.
