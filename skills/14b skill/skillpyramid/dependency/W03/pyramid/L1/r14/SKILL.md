---
name: assembly-station-prerequisite-check
description: |
  Validate shape_joint prerequisite for assemble_unit using shared validation logic
---

# Assembly-Station Prerequisite Check

## Purpose
Ensure output:shape_joint is available in starting_stock or available_outputs before executing assemble_unit, leveraging shared prerequisite validation logic

## When to Use
Before invoking `assemble_unit` when unmet prerequisites are suspected based on prior operation failures or acceptance rules

## Inputs / Expected Context
- Current available_outputs list
- Target processing step `assemble_unit`'s known input requirements (specifically output:shape_joint)
- Starting_stock contents
- Episode-completed operations history

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: checking assemble_unit prerequisites | provides: validation confirmation]
2. If validation confirms output:shape_joint is available, proceed with assemble_unit execution
3. If validation fails, reject execution to prevent workpiece scrapping

## Verification
Check availability of output:shape_joint in starting_stock or available_outputs list as per `assemble_unit`'s input requirements

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validation confirmation that output:shape_joint is available for the `assemble_unit` processing step
