---
name: dependency-w06-r01
description: |
  Produce treated core by reusing shaped joint from shared operation
---

### Provisional Skill: Treated Core Production with Joint Shaping  
**Supported Rule:** When target output is `output:treat_core` and `output:shape_joint` is required, execute `reuse-shape-joint` first to produce the shaped joint, then apply `treat_core` to generate the final output.  
**Applicability:** Valid when `output:activate_joint` is available in starting_stock and `output:shape_joint` is needed as a prerequisite.  
**Observed Validity:** Confirmed in this instance: `reuse-shape-joint` was executed first to produce `output:shape_joint`, which enabled `treat_core` to be applied successfully, yielding the required output and enabling submission via `finish_work_order`.  

## Purpose
Produce the treated core output by reusing the shaped joint from a shared operation.

## When to Use
When the target output is `output:treat_core` and `output:shape_joint` is required as a prerequisite.

## Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.

## Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. Execute the `treat_core` tool to generate `output:treat_core`.

## Verification
Check that `output:treat_core` is available in `available_outputs`.

## Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.
- `reuse-shape-joint` must be executed before `treat_core`.

## Output
- `output:treat_core` produced by the core-treatment station.
