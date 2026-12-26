---
name: dependency-w02-r03
description: |
  Direct activation of joint with sequential prerequisite validation
---

### Direct Joint Activation with Prerequisite Validation

## Purpose
Activates a joint directly while enforcing sequential prerequisite validation through the sequential-prerequisite-validation skill.

## When to Use
For work orders targeting `output:activate_joint` with no additional dependencies in `starting_stock`, ensuring strict sequential execution of operations.

## Inputs / Expected Context
- Target output: `output:activate_joint`
- No additional dependencies in `starting_stock`
- Sufficient work units (≥1)
- Access to `activate_joint` tool and `finish_work_order` submission

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: no dependencies | provides: prerequisite validation]
2. Run the joint-activation station to produce `output:activate_joint`
3. Use `inspect` to confirm `output:activate_joint` is available
4. Submit via `finish_work_order` to complete the work order

## Verification
- Confirm prerequisite validation completes successfully
- Ensure `output:activate_joint` appears in available_outputs
- Validate submission via `finish_work_order` completes without errors

## Constraints / Guardrails
- **Strict Validation**: Fails if dependencies are missing despite claims of none
- **Sequential Enforcement**: No parallel execution of dependent operations
- **No Resource Reuse**: Work units consumed in validation cannot be reused
- **Target Specificity**: Only valid for `output:activate_joint` targets

## Output
A validated `output:activate_joint` ready for submission, with no intermediate processing steps required
