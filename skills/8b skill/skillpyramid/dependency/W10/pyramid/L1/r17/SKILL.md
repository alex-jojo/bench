---
name: dependency-w10-r17
description: |
  Executes the packaging-station tool (`package_unit`) using the shared direct-execution pattern via `execute-tool-directly` when prerequisites are met.
---

## Purpose
Executes the packaging-station tool (`package_unit`) using the shared direct-execution pattern when prerequisites are met.

## When to Use
When the prerequisite for `package_unit` is confirmed to be present in starting_stock and no intermediate steps are required.

## Inputs / Expected Context
- The prerequisite output must be present in starting_stock.
- The target output is the direct result of the `package_unit` tool's execution.

## Workflow
1. Confirm the prerequisite is available in starting_stock.
2. [reuse skill: execute-tool-directly | when: prerequisite is present | provides: package_unit output]
3. Verify the `package_unit` output is listed in available_outputs.

## Verification
Check that the `package_unit` output is listed in available_outputs after execution.

## Constraints / Guardrails
- The prerequisite must be present in starting_stock; otherwise, this operation is invalid.
- This operation cannot be used if the tool's execution requires additional steps beyond the starting_stock.
- Relies on the `execute-tool-directly` skill to handle actual tool execution.

## Output
The output produced by the executed `package_unit` tool.
