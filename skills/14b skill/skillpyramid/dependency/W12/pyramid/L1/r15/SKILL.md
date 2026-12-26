---
name: dependency-w12-r15
description: |
  Tuning-Station Output Production with Prerequisite Validation
---

# Tuning-Station Output Production with Prerequisite Validation

## Purpose
Produce `output:tune_unit` while ensuring core/joint prerequisites are validated through shared foundational operations

## When to Use
When executing tuning operations that require validated core treatment and joint activation as foundational prerequisites

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
[reuse skill: core-treatment-activation-validation | when: core/joint preparation | provides: treated core + activated joint]
1. Execute `form_core` → `assemble_unit` → `shape_joint` → `tune_unit` sequence
2. Validate all processing prerequisites for `output:tune_unit` (including implicit dependencies)

## Verification
- Confirm availability of `output:treat_core` and `output:activate_joint` from reused skill
- Ensure no processing errors or workpiece scrapping during execution
- Verify all acceptance rules for `output:tune_unit` are satisfied

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- All acceptance rules for `output:tune_unit` must be explicitly satisfied before submission

## Output
- `output:tune_unit` (if all prerequisites and acceptance rules are satisfied)
- Diagnostic information about unmet prerequisites if production fails
