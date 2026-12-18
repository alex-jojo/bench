---
name: dependency-w10-r15
description: |
  Handles calibration of the bench by delegating direct tool execution when prerequisites are met.
---

## Purpose
Handles calibration of the bench by delegating direct tool execution when prerequisites are met.

## When to Use
When `calibrate_bench` prerequisites are confirmed to be present in starting_stock and no intermediate steps are required.

## Inputs / Expected Context
- `treat_core` and `form_core` must be present in starting_stock.
- The `calibrate_bench` tool must be available for execution.

## Workflow
1. [reuse skill: execute-tool-directly | when: treat_core and form_core are present in starting_stock | provides: direct calibration execution]
2. Verify `calibrate_bench` output is available in available_outputs.

## Verification
Check that `calibrate_bench` output is listed in available_outputs after execution.

## Constraints / Guardrails
- The prerequisite `treat_core` and `form_core` must be present in starting_stock; otherwise, this operation is invalid.
- This operation cannot be used if the tool's execution requires additional steps or prerequisites beyond the starting_stock.

## Output
The output produced by the `calibrate_bench` tool.
