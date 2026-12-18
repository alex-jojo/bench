---
name: dependency-w10-r04
description: |
  Provisional Skill: Direct Shaping from Activated Joint
---

## Purpose
Executes the `shape_joint` tool directly when `output:activate_joint` is present in starting_stock, producing `output:shape_joint` without intermediate steps.

## When to Use
When the `output:activate_joint` is confirmed to be present in starting_stock and no intermediate processing is required for the target `output:shape_joint`.

## Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.
- The work order's target is `output:shape_joint`.

## Workflow
1. [reuse skill: execute-tool-directly | when: `output:activate_joint` is in starting_stock | provides: direct tool execution]
2. Execute the `shape_joint` tool using the verified prerequisite.
3. Confirm `output:shape_joint` appears in available_outputs after execution.

## Verification
Check that `output:shape_joint` is listed in available_outputs following the tool execution.

## Constraints / Guardrails
- Only valid when `output:activate_joint` is present in starting_stock; otherwise, this operation is invalid.
- Cannot be used if additional processing steps (e.g., calibration) are required for `output:shape_joint`.

## Output
The `output:shape_joint` produced by directly executing the `shape_joint` tool.
