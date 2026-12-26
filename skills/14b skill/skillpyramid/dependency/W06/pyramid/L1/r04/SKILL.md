---
name: dependency-w06-r04
description: |
  Provisional Skill: Shaped Joint Production with Core Formation Reuse
---

# Shaped Joint Production with Core Formation Reuse

## Purpose
Produce a shaped joint output by reusing the `form-core-output` atomic capability and executing the `shape_joint` tool when `output:activate_joint` is present in the starting stock.

## When to Use
When the starting stock contains `output:activate_joint` and the target requires `output:shape_joint` as the final deliverable.

## Inputs / Expected Context
- Starting stock with `output:activate_joint`
- No prior `output:form_core` or `output:shape_joint`
- Sufficient work units (1 unit consumed for `form_core`, 1 unit for `shape_joint`)

## Workflow
1. [reuse skill: form-core-output | when: output:form_core not present | provides: output:form_core]
2. Execute the `shape_joint` tool at the joint-shaping station if `output:activate_joint` is present in the starting stock.
3. Confirm the production of `output:shape_joint` via inspection.
4. Use `finish_work_order` to submit the shaped joint output as the target.

## Verification
Check `available_outputs` after processing to confirm both `output:form_core` (via reuse) and `output:shape_joint` are present.

## Constraints / Guardrails
- Single-use operation: Repeating `form_core` or `shape_joint` after completion will scrap the workpiece.
- Requires `output:activate_joint` in starting stock; otherwise, `shape_joint` cannot be executed.
- No implicit dependencies on `calibrate_bench` or `treat_core` in this scenario.

## Output
`output:shape_joint` produced by the joint-shaping station, with `output:form_core` generated via reuse of the `form-core-output` skill.
