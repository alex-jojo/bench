---
name: dependency-w02-r03
description: |
  Activate Joint for Target Output with Prerequisite Validation
---

# Activate Joint for Target Output

## Purpose
Execute the `activate_joint` tool to produce `output:activate_joint` after validating all required prerequisites to prevent irreversible failure.

## When to Use
When the target is solely `output:activate_joint` and the workpiece has not yet been processed for any prerequisites (e.g., no prior core-forming or joint-shaping steps).

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Confirmation that `output:activate_joint` is not already present
- No required inputs for `activate_joint` (as per tool definition)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. Inspect current `available_outputs` to confirm no conflicting outputs exist
3. Execute `activate_joint` tool to produce `output:activate_joint`
4. Verify output availability via inspection
5. Submit via `finish_work_order` if validation and execution succeed

## Verification
Confirm `validate-prerequisites` successfully verifies no missing inputs for `activate_joint`, and inspection confirms `output:activate_joint` is available post-execution.

## Constraints / Guardrails
- Only applicable when `activate_joint` has no declared input requirements
- Cannot be used if `output:activate_joint` already exists in `available_outputs`
- Repeating this workflow after a failed activation will permanently scrap the workpiece

## Output
`output:activate_joint` produced successfully with verified prerequisite compliance
