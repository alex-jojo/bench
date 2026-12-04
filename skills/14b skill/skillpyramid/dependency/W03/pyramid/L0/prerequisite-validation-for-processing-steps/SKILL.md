---
name: prerequisite-validation-for-processing-steps
description: |
  Verify required outputs/dependencies are available before executing any processing step
---

# Prerequisite Validation for Processing Steps

## Purpose
Ensure all required outputs and dependencies are present in starting_stock or available_outputs before executing a processing step to avoid irreversible workpiece scrapping

## When to Use
Before invoking any processing tool (e.g., `form_core`, `shape_joint`, `assemble_unit`, `package_unit`) when unmet prerequisites are suspected based on prior operation failures or acceptance rules

## Inputs / Expected Context
- Current available_outputs list
- Target processing step's known input requirements (e.g., `treat_core` required for `form_core`, `activate_joint` required for `shape_joint`)
- Starting_stock contents
- Episode-completed operations history

## Workflow
[reuse skill: prerequisite-validation-for-processing-steps | when: before processing step | provides: validation confirmation]
1. Identify the target processing step's required inputs based on tool definitions and acceptance rules
2. Check if all required outputs are present in starting_stock or available_outputs
3. Validate that no prerequisite steps have been repeated or skipped
4. Confirm that all dependencies are met in the correct order
5. If all prerequisites are satisfied, proceed with the processing step; otherwise, reject execution to prevent workpiece scrapping

## Verification
Check availability of all required outputs in starting_stock or available_outputs list as per the target processing step's input requirements

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validation confirmation that all required outputs/dependencies are available for the target processing step
