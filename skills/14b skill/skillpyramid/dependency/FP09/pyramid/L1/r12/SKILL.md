---
name: dependency-fp09-r12
description: |
  Door Position Resolution Workflow with Reused Structural Base
---

# Door Position Resolution Workflow with Reused Structural Base

## Purpose
Resolve door positions in model coordinates by reusing a preprocessed structural base (axes and plan) and completing task-specific wall-network operations.

## When to Use
When door positioning requires a validated structural base (axes and plan) and `assembled_plan`/`split_axes` are not already confirmed in starting_stock.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `split_axes` (from prior structural base processing)

## Workflow
[reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]
1. Weld coincident endpoints into a wall network using `weld_endpoints` to produce `wall_network`.
2. Resolve door positions in model coordinates using `resolve_door_positions` to generate `door_positions`.

## Verification
Confirm `door_positions` is present in inventory and `wall_network` is validated as topologically complete.

## Constraints / Guardrails
- Requires `assembled_plan` and `split_axes` to already exist in inventory (from shared structural base processing).
- Cannot bypass `weld_endpoints` as `split_axes` alone lacks topological connectivity for door positioning.
- Reusing `process-structural-axes` is mandatory if `assembled_plan`/`split_axes` are not confirmed in starting_stock.

## Output
`door_positions` (model-coordinate door locations)
