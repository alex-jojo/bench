---
name: dependency-w01-r03
description: |
  Use direct tool execution for joint activation when prerequisites are unnecessary
---

# Direct Activation for Joint Output (Delegated)

## Purpose
Delegate to the `direct-tool-execution` skill to produce `output:activate_joint` when no prerequisites are required

## When to Use
When the target is explicitly `output:activate_joint` and no prior processing steps (e.g., shape_joint, calibrate_bench) are required by the work order

## Inputs / Expected Context
- Empty starting_stock for `output:activate_joint`
- No prior processing steps required
- Target output explicitly matches `output:activate_joint`

## Workflow
1. [reuse skill: direct-tool-execution | when: single-tool output required | provides: direct tool execution]
2. Confirm output availability via inspection
3. Submit via finish_work_order when the target output is achieved

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Only applicable when `activate_joint` tool execution has no dependencies
- Cannot be used if prerequisites like `shape_joint` or `calibrate_bench` are implicitly required
- Repeating the operation scrapps the workpiece

## Output
`output:activate_joint` produced directly by the `activate_joint` tool
