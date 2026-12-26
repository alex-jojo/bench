---
name: dependency-fp09-r13
description: |
  Deliver floor slabs after wall network construction and door position resolution
---

### Floor Slab Construction

## Purpose
Generate floor slabs using the `build_floor_slabs` tool after completing wall network calibration and door positioning.

## When to Use
When `wall_network` and `door_positions` are available in the inventory. Required before publication of floor slabs.

## Inputs / Expected Context
- `wall_network` from intersection splitting and endpoint welding
- `door_positions` resolved from wall openings
- `build_floor_slabs` tool availability

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall network needed | provides: wall network]
2. Execute `resolve_door_positions` to confirm door placements
3. Run `build_floor_slabs` to create final floor slabs

## Verification
Confirm presence of `floor_slabs` in inventory after execution. Validate that wall network and door positions were correctly processed.

## Constraints / Guardrails
- Requires complete wall network and resolved door positions
- Cannot proceed without `build_floor_slabs` tool
- Must occur after all calibration and positioning steps

## Output
`floor_slabs` for structural completion and publication
