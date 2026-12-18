---
name: dependency-w10-r20
description: |
  Ensures packaging is executed before delivery using direct tool execution
---

## Purpose
Executes the `package_unit` tool directly when its prerequisite is present in starting_stock, ensuring packaging occurs before delivery.

## When to Use
When the `package_unit` tool requires direct execution and its prerequisite is confirmed in starting_stock, immediately before submitting for delivery.

## Inputs / Expected Context
- The `package_unit` prerequisite must be present in starting_stock.
- The `deliver` tool must be prepared for execution after packaging.

## Workflow
1. [reuse skill: execute-tool-directly | when: package_unit prerequisite is present | provides: package_unit output]
2. Execute `deliver` tool after confirming `package_unit` output is available in available_outputs.

## Verification
Check that `package_unit` output appears in available_outputs before executing `deliver`.

## Constraints / Guardrails
- The prerequisite for `package_unit` must be present in starting_stock; otherwise, this operation is invalid.
- This operation cannot be used if the `deliver` tool's execution requires additional steps beyond packaging.

## Output
The output produced by the executed tool (e.g., packaged_unit)
