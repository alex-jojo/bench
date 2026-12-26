---
name: dependency-w12-r03
description: |
  Direct Activation for Target Output with Reuse Reference
---

# Direct Activation for Target Output

## Purpose
Execute `activate_joint` directly when the target is `output:activate_joint` by reusing the shared core-treatment-activation-validation skill.

## When to Use
When the target is `output:activate_joint` and the workpiece has no pre-existing processed components in `starting_stock`.

## Inputs / Expected Context
- Unprocessed workpiece with empty `starting_stock`
- No conflicting resources or incomplete operations

## Workflow
[reuse skill: core-treatment-activation-validation | when: target is `output:activate_joint` | provides: `output:activate_joint`]

## Verification
- Confirm availability of `output:activate_joint` post-processing
- Ensure no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation ensures `activate_joint` is executed only when appropriate

## Output
- `output:activate_joint` (joint activation)
