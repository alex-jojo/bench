---
name: dependency-w12-r17
description: |
  Packaging-Station Output Dependency with Reuse Validation
---

# Packaging-Station Output Dependency with Reuse Validation

## Purpose
Ensure prerequisite validation for packaging-station output (`output:package_unit`) by delegating to core-treatment-activation-validation.

## When to Use
When preparing to execute `package_unit`, after completing `assemble_unit` but before attempting packaging, to verify `output:tune_unit` availability and foundational prerequisites.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- Completion of `[reuse skill: core-treatment-activation-validation | when: prerequisite check | provides: validated dependencies]` to ensure `output:treat_core` and `output:activate_joint` are available
- No conflicting resources or incomplete operations

## Workflow
1. Execute `[reuse skill: core-treatment-activation-validation | when: prerequisite check | provides: validated dependencies]` to ensure core treatment (`output:treat_core`) and joint activation (`output:activate_joint`) are completed
2. Proceed with `assemble_unit` to produce `output:assemble_unit`
3. Attempt `package_unit` only after confirming `output:tune_unit` is available in available_outputs

## Verification
- Confirm availability of `output:treat_core` and `output:activate_joint` via the reused validation skill
- Ensure `output:tune_unit` is present in available_outputs before attempting `package_unit`
- Validate no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation via `[reuse skill: core-treatment-activation-validation | when: prerequisite check | provides: validated dependencies]` must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- `output:tune_unit` must be explicitly generated before `package_unit` can be attempted

## Output
- Validated prerequisite dependencies for `package_unit`
- `output:package_unit` (if prerequisites are met)
