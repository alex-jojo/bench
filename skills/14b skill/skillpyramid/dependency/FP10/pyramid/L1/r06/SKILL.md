---
name: dependency-fp10-r06
description: |
  Provisional Skill for Room Floor Delivery (Instance FP10) with Reused Wall Network Preparation
---

# Provisional Skill for Room Floor Delivery (Instance FP10) with Reused Wall Network Preparation

## Purpose
Deliver room floor slabs by reusing a prepared wall network and door positions, then executing floor slab construction.

## When to Use
When delivering room floor slabs (`floor_slabs`) and requiring a pre-established wall network and door positions as prerequisites.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. **Reuse wall network and door position preparation** ([reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions needed | provides: wall_network and door_positions]).
2. **Build floor slabs** (`build_floor_slabs`) using the established wall network.
3. **Publish** the deliverable with `floor_slabs` confirmed in the inventory.

## Verification
Confirm that `floor_slabs` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Reuse of `wall-network-and-door-position-preparation` must be completed before invoking `build_floor_slabs`.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites.

## Output
- `floor_slabs` (room floor slabs for delivery)
