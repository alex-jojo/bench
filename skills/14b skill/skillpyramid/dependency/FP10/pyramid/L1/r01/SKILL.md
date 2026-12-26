---
name: dependency-fp10-r01
description: |
  Door Position Resolution Workflow with Reused Wall Preparation
---

# Door Position Resolution Workflow with Reused Wall Preparation

## Purpose
Deliver door positions in model coordinates by reusing a shared wall network preparation workflow, ensuring consistency across multiple skills.

## When to Use
When resolving door positions for FP10, leveraging the shared wall network and door position preparation workflow as a prerequisite.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. **Calibrate the assembled drawing** (`calibrate_mosaic`) to establish metric alignment.
2. [reuse skill: wall-network-and-door-position-preparation | when: assembled_plan and wall_axes available | provides: wall_network and door_positions]

## Verification
Confirm that `door_positions` is present in the confirmed inventory after execution.

## Constraints / Guardrails
- `calibrate_mosaic` must precede the reused workflow to ensure metric alignment.
- The reused workflow must be executed in sequence; reordering voids the candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites.

## Output
- `door_positions` (model-coordinate door placements)
