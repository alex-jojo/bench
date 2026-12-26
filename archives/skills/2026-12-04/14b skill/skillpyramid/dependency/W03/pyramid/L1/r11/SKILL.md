---
name: dependency-w03-r11
description: |
  Core Formation Dependency on Treatment (with prerequisite validation via shared skill)
---

# Core Formation Dependency on Treatment

## Purpose
Ensure the `treat_core` operation is completed before executing `form_core`, leveraging shared prerequisite validation logic to prevent workpiece scrapping

## When to Use
When executing the `form_core` processing step, to confirm `treat_core` has been completed and is available in starting_stock or available_outputs

## Inputs / Expected Context
- Target processing step `form_core`
- Known input requirement: `treat_core` must be completed before `form_core`
- Starting_stock contents
- Episode-completed operations history

## Workflow
1. Identify the target processing step `form_core` and its known input requirement (`treat_core` required)
2. [reuse skill: prerequisite-validation-for-processing-steps | when: dependency check | provides: validation confirmation]
3. Confirm that `treat_core` is present in starting_stock or available_outputs and properly sequenced
4. If all prerequisites are satisfied, proceed with `form_core`; otherwise, reject execution to prevent workpiece scrapping

## Verification
Check that the shared prerequisite validation skill confirms `treat_core` is available and properly sequenced before `form_core`

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Confirmation that `treat_core` prerequisite is validated and properly sequenced for `form_core` execution
