---
name: dependency-w05-r02
description: |
  Provisional Skill: Form Core Output Production with Prerequisite Validation
---

# Core Formation Output Production with Prerequisite Validation

## Purpose  
Produce `output:form_core` by delegating prerequisite validation to a shared atomic skill, ensuring safe execution of core operations.

## When to Use  
When the target is explicitly `output:form_core` and it is not present in the starting stock, but prerequisite inputs (e.g., `output:treat_core`) are available.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation `form_core`  
- Acceptance rules requiring direct production of `output:form_core`  

## Workflow  
1. **Inspect** the workpiece to confirm availability of all required inputs for `form_core`.  
2. **Validate prerequisites** using [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations].  
3. **Execute** `form_core` to generate the required output if validation succeeds.  
4. **Confirm** the output is available via inspection before proceeding to submission.  

## Verification  
- Confirm that all required inputs for `form_core` are explicitly listed in `available_outputs` via `inspect`.  
- Ensure the prerequisite validation step completes without errors.  
- Verify `output:form_core` is present after executing `form_core`.  

## Constraints / Guardrails  
- Cannot be bypassed; skipping validation guarantees failure for `form_core`.  
- Must be executed before any `form_core` step that relies on unverified prerequisites.  

## Output  
- `output:form_core` produced via successful execution of the `form_core` tool after prerequisite validation.
