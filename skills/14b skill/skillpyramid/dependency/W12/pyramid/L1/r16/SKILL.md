---
name: dependency-w12-r16
description: |
  Provisional Skill: Packaging-Station Output Dependency
---

# Packaging-Station Output Dependency

## Purpose
Ensure `output:package_unit` is produced only after `assemble_unit` completes, with prerequisite validation via core-treatment-activation-validation.

## When to Use
When packaging-station output (`output:package_unit`) is required, ensuring `assemble_unit` is completed and prerequisites are validated.

## Inputs / Expected Context
- Workpiece with `output:assemble_unit` available
- `output:treat_core` and `output:activate_joint` from core-treatment-activation-validation
- No conflicting resources or incomplete operations

## Workflow
[reuse skill: core-treatment-activation-validation | when: prerequisite validation | provides: validated prerequisites]
1. Validate prerequisites using core-treatment-activation-validation to confirm `assemble_unit` is completed and `output:treat_core`/`output:activate_joint` are available.
2. Execute `package_unit` to produce `output:package_unit` (packaging-station output), ensuring `assemble_unit` is a prerequisite.

## Verification
- Confirm `output:package_unit` is available post-processing
- Ensure no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- `assemble_unit` must complete before `package_unit` (prerequisite validation enforced)
- `output:treat_core`/`output:activate_joint` must be validated via core-treatment-activation-validation
- Reuse existing outputs like `output:treat_core` but do not assume they fulfill all prerequisites

## Output
- `output:package_unit` (packaging-station output)
