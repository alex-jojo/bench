---
name: execute-tool-directly
description: |
  Executes a tool directly when prerequisites are met in starting_stock, delegating to a reusable atomic operation.
---

## Purpose
Provides a standardized way to execute tools directly when their prerequisites are available in starting_stock, forming the basis for task-specific workflows.

## When to Use
When a tool's prerequisite is confirmed in starting_stock and direct execution is required without intermediate steps.

## Inputs / Expected Context
- A tool name (e.g., treat_core, form_core)
- A prerequisite output name (e.g., calibrate_bench)
- The target output name (e.g., treated_core)

## Workflow
1. [reuse skill: execute-tool-directly | when: prerequisite confirmed | provides: direct tool execution]
2. Validate the prerequisite exists in starting_stock.
3. Execute the specified tool.
4. Confirm the tool's output appears in available_outputs.

## Verification
Check that the tool's output is in available_outputs and matches the expected result.

## Constraints / Guardrails
- Requires prerequisite to be in starting_stock; otherwise, operation fails.
- Cannot execute tools requiring additional steps beyond starting_stock.
- Must specify exact tool name and output.

## Output
The output produced by the executed tool (e.g., treated_core, shaped_joint)
