---
name: dependency-fp09-r15
description: |
  Resolve Door Positions with Structural Base Prerequisite
---

# Resolve Door Positions for Submission

## Purpose
Generate required `door_positions` output by delegating structural base preparation to a shared operation, then executing door positioning logic.

## When to Use
When resolving door positions requires a validated structural base (processed axes and assembled plan) but no further calibration or plan assembly is needed.

## Inputs / Expected Context
- `split_axes` (processed wall axes from structural base preparation)
- `assembled_plan` (registered drawing fragments from structural base preparation)

## Workflow
[reuse skill: process-structural-axes | when: structural base ready | provides: processed axes and plan]
1. Execute `resolve_door_positions` tool to produce `door_positions` output.

## Verification
Confirm `door_positions` is present in inventory and submission succeeds with all required deliverables.

## Constraints / Guardrails
- Must ensure structural base prerequisites are completed before invocation
- Cannot bypass structural base preparation through direct door positioning

## Output
`door_positions` (model coordinates of scheduled openings)
