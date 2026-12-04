---
name: dependency-w05-r04
description: |
  Direct Shaping of Joint with Prerequisite Validation
---

# Direct Shaping of Joint with Prerequisite Validation

## Purpose  
Execute `shape_joint` after validating prerequisites through a shared validation step to ensure safe execution and avoid irreversible failures.

## When to Use  
When the starting stock includes `output:activate_joint` and no other dependencies are required for `shape_joint`. The shared validation step ensures this remains true across configurations.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Confirmation that `output:activate_joint` is present in starting stock  

## Workflow  
1. **Inspect** the workpiece to confirm availability of required inputs for `shape_joint`.  
2. **Reuse** [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations] to validate dependencies for `shape_joint`.  
3. **Proceed** with executing `shape_joint` only if validation confirms all prerequisites are satisfied.  
4. **Submit** via `finish_work_order` once `output:shape_joint` is produced, confirming no missing prerequisites were encountered.  

## Verification  
- Confirm the shared validation step checks for `output:activate_joint` and any other dependencies of `shape_joint`.  
- Ensure no `missing_processing_prerequisite` errors occur during `shape_joint` execution.  

## Constraints / Guardrails  
- Cannot bypass prerequisite validation; skipping it guarantees failure for dependent operations.  
- Must execute validation before any core operation relying on unverified prerequisites.  

## Output  
- `output:shape_joint` produced after confirming all prerequisites are met via the shared validation step.
