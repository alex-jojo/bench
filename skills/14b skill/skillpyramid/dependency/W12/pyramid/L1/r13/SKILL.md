---
name: dependency-w12-r13
description: |
  Assembly-Station Output Production with Prerequisite Validation
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose
Execute assembly-unit output production while leveraging foundational prerequisite validation through reuse.

## When to Use
When attempting to run `assemble_unit` after ensuring core treatment, joint activation, and other prerequisites are validated via reuse.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core treatment and joint activation required | provides: validated prerequisites]
2. Execute `assemble_unit` to produce `output:assemble_unit` (assembly-station output)

## Verification
- Confirm availability of `output:assemble_unit` post-processing
- Ensure no processing errors or workpiece scrapping during execution
- Verify prerequisite dependencies (via reuse of `core-treatment-activation-validation`) are fulfilled before invoking `assemble_unit`

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- `assemble_unit` requires all its inputs to be present before execution (prerequisites must be validated via reuse skill)
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)

## Output
- `output:assemble_unit` (assembly-station output)
- Verified prerequisite dependencies for downstream operations
