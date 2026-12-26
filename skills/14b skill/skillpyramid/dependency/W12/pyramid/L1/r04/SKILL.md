---
name: dependency-w12-r04
description: |
  Shaped Joint Production with Reused Core/Prerequisite Operations
---

# Shaped Joint Production with Reused Core/Prerequisite Operations

## Purpose
Produce *shaped joint output* by leveraging the *activated joint output* after validating core treatment and prerequisite dependencies through a local reuse of the core-treatment-activation-validation skill.

## When to Use
When the *activated joint output* is available in starting stock and the *shaped joint output* is required, with prerequisite validation for downstream operations.

## Inputs / Expected Context
- *Activated joint output* (`output:activate_joint`) present in starting stock via reuse of `core-treatment-activation-validation`
- No conflicting resources or incomplete operations

## Workflow
[reuse skill: core-treatment-activation-validation | when: activate_joint needed | provides: activate_joint]
1. Use `shape_joint` to transform the *activated joint output* into the *shaped joint output* (`output:shape_joint`)
2. Submit via `finish_work_order` once `output:shape_joint` is available

## Verification
- Confirm `output:shape_joint` is available post-processing
- Ensure no processing errors or workpiece scrapping during execution
- Validate prerequisite dependencies through reuse reference

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `shape_joint` requires `activate_joint`)

## Output
- `output:shape_joint` (shaped joint output)
