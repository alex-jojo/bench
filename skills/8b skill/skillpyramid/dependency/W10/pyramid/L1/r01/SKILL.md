---
name: dependency-w10-r01
description: |
  Executes treat_core tool using execute-tool-directly for treated core output
---

## Purpose
Executes the treat_core tool via the execute-tool-directly skill to produce the treated core output when prerequisites are met.

## When to Use
When the treat_core tool's prerequisite is confirmed in starting_stock and direct execution is required for treated core output.

## Inputs / Expected Context
- The prerequisite output must be present in starting_stock
- Target output: `output:treat_core`
- Tool to execute: `treat_core`

## Workflow
1. Confirm the prerequisite is available in starting_stock
2. [reuse skill: execute-tool-directly | when: "Execute treat_core tool" | provides: "Direct tool execution for treated core"]
3. Verify `output:treat_core` is listed in available_outputs

## Verification
Check that `output:treat_core` appears in available_outputs after execution

## Constraints / Guardrails
- Prerequisite must be present in starting_stock; otherwise operation fails
- Cannot execute tools requiring additional steps beyond starting_stock
- Must specify exact tool name and target output

## Output
The treated core output (`output:treat_core`) produced by executing the treat_core tool
