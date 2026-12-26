---
name: dependency-fp08-r15
description: |
  Build Floor Slabs After Room Boundaries (via shared wall network generation)
---

# Build Floor Slabs After Room Boundaries

## Purpose
Generate floor slabs using room boundaries derived from a shared wall network generation workflow

## When to Use
When creating floor slabs after establishing spatial room boundaries through wall network analysis

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `split_axes` from intersection processing

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: preparing for floor slabs | provides: wall_network and room_boundaries]
2. Execute `build_floor_slabs` to generate `floor_slabs`

## Verification
Confirm presence of `floor_slabs` in confirmed inventory

## Constraints / Guardrails
- Requires successful completion of wall network and room boundary generation
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and wall opening operations

## Output
- `floor_slabs` (room-specific structural elements)
