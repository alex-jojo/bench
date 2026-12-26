---
name: dependency-fp05-r15
description: |
  Resolve Door Positions Using Prepped Wall Network
---

# Resolve Door Positions Using Prepped Wall Network

## Purpose
Generate model coordinates for scheduled openings by leveraging a pre-established wall network (`wall_network`) to ensure geometric accuracy.

## When to Use
After wall-network-preparation has completed successfully, and before submitting deliverables requiring door position data.

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `metric_mosaic` (from calibrate_mosaic if required for alignment)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall geometry assembly | provides: connected wall network]
2. Execute `resolve_door_positions` to map openings to model coordinates using the prepped wall network as reference

## Verification
Confirm `door_positions` is present in available_outputs after execution

## Constraints / Guardrails
- Must be executed after wall-network-preparation completes successfully
- Requires valid `wall_network` with resolved endpoints
- Cannot be rerun after completion (single-use processing)

## Output
`door_positions` (model coordinates for all scheduled openings)
