---
name: dependency-w03-r12
description: |
  Joint Shaping Prerequisites with Reuse
---

# Joint Shaping Prerequisites with Reuse

## Purpose
Ensure `output:activate_joint` is completed before executing `shape_joint` by delegating prerequisite validation to a shared pattern

## When to Use
Before invoking `shape_joint` when unmet prerequisites are suspected based on prior operation failures or acceptance rules

## Inputs / Expected Context
- Current available_outputs list
- Target processing step `shape_joint`'s known input requirements
- Starting_stock contents
- Episode-completed operations history

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: checking prerequisites for shape_joint | provides: validation confirmation]
2. If validation confirms `output:activate_joint` is available, proceed with `shape_joint`
3. If validation fails, reject execution to prevent workpiece scrapping

## Verification
Check that `output:activate_joint` is present in starting_stock or available_outputs before executing `shape_joint`

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- `output:activate_joint` must be explicitly validated before `shape_joint` execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Confirmation that `output:activate_joint` is available for `shape_joint` execution
