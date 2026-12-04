---
name: dependency-w03-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency Chain
---

# Assembly-Station Output Dependency Chain

## Purpose
Validate and enforce required dependencies for the assembly station (`assemble_unit`) while preserving unresolved edge cases

## When to Use
Before executing `assemble_unit` when dependencies like `calibrate_bench`, `shape_joint`, or `treat_core` might be incomplete

## Inputs / Expected Context
- Current available_outputs list
- Starting_stock contents
- Episode-completed operations history
- Known dependency hierarchy: `assemble_unit` → `calibrate_bench`, `shape_joint`, `treat_core` → `form_core`

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: dependency check | provides: validated prerequisites]
2. If validation confirms all prerequisites are met, proceed with `assemble_unit`
3. If validation fails, investigate missing dependencies (e.g., `form_core` for `treat_core` or other unresolved cases)

## Verification
Check that prerequisite validation was completed successfully and that all required outputs (`calibrate_bench`, `shape_joint`, `treat_core`) are available in starting_stock or available_outputs

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- Unresolved dependency cases (e.g., `activate_joint` or `tune_unit` requirements) should be investigated separately
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validation confirmation that all required outputs/dependencies are available for `assemble_unit`, with unresolved cases flagged for further investigation
