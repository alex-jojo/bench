---
name: dependency-fp08-r08
description: |
  Provisional Skill: Floor Slab Delivery Workflow with Reuse
---

# Floor Slab Delivery Workflow with Reuse

## Purpose
Generate floor slabs for enclosed rooms by reusing a shared wall network and room boundary generation process

## When to Use
When preparing to deliver floor slabs after confirming wall footprints and wall network prerequisites

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes and split axes available | provides: wall network and room boundaries]
2. Execute `build_wall_footprints` to generate `wall_footprints`
3. Execute `build_floor_slabs` to generate `floor_slabs`

## Verification
Confirm presence of both `wall_footprints` and `floor_slabs` in confirmed inventory

## Constraints / Guardrails
- Requires `wall_network` and `wall_footprints` to be complete before building floor slabs
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and wall opening operations

## Output
- `floor_slabs` (structural floor elements for enclosed rooms)
