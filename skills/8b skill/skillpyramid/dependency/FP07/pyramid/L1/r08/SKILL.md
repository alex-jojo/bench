---
name: dependency-fp07-r08
description: |
  Skill: Building Floor Slabs Requires Assembled Plan and Wall Network Preparation
---

# Building Floor Slabs Requires Assembled Plan and Wall Network Preparation

## Purpose
Generate floor slabs using the `build_floor_slabs` tool after ensuring the assembled plan and wall network are prepared.

## When to Use
After assembling fragmented sheets and preparing the wall network, when floor slabs are required as a deliverable.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_network` (from wall network preparation sequence)
- `room_boundaries` (optional, for room-specific slab adjustments)

## Workflow
1. **Prepare Wall Network**: [reuse skill: wall-network-preparation | when: assembled_plan is available | provides: wall_network, room_boundaries]
2. **Build Floor Slabs**: Apply `build_floor_slabs` to generate the required `floor_slabs` output.

## Verification
Confirm the presence of `floor_slabs` in the inventory after execution.

## Constraints / Guardrails
- Must be executed after wall network preparation; skipping this step voids the floor slabs.
- Requires `assembled_plan` as a foundational input.
- Cannot be used independently of downstream tasks requiring floor slabs.

## Output
- `floor_slabs` (generated floor structure)
