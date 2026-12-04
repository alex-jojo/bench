---
name: dependency-w03-r15
description: |
  Tuning-Station Output Dependency with Prerequisite Validation
---

# Tuning-Station Output Dependency

## Purpose
Ensure tuning-unit prerequisites are validated before execution, delegating to shared validation logic

## When to Use
Before invoking `tune_unit` when unmet prerequisites are suspected based on prior operation failures or acceptance rules

## Inputs / Expected Context
- Current available_outputs list
- Target processing step's known input requirements (e.g., `treat_core` required for `form_core`, `activate_joint` required for `shape_joint`)
- Starting_stock contents
- Episode-completed operations history

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: check prerequisites | provides: validation confirmation]
2. Confirm `output:assemble_unit` and `output:treat_core` are available in starting_stock or available_outputs
3. Verify no prerequisite steps have been repeated or skipped
4. Ensure calibration and packaging dependencies (if required) are completed
5. If all prerequisites are satisfied, proceed with `tune_unit`; otherwise, reject execution to prevent workpiece scrapping

## Verification
Check that prerequisite validation confirmed success and all required outputs are available for `tune_unit`

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validation confirmation that all required outputs/dependencies are available for `tune_unit`
