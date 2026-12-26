---
name: dependency-w12-r12
description: |
  Shaped Joint Production Workflow with Reused Prerequisites
---

# Shaped Joint Production Workflow

## Purpose
Produce `output:shape_joint` by ensuring prerequisite operations (joint activation and validation) are completed before execution.

## When to Use
When producing `output:shape_joint` and requiring validation of processing prerequisites.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: prerequisite validation needed | provides: activate_joint and prerequisite verification]
2. Execute `shape_joint` to produce `output:shape_joint` (shaped joint)

## Verification
- Confirm availability of `output:activate_joint` from reused skill
- Ensure `shape_joint` execution succeeds without prerequisite errors
- Validate no workpiece scrapping during processing

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation (via reused skill) must occur before `shape_joint` execution

## Output
- `output:shape_joint` (shaped joint)
