---
name: dependency-fp08-r13
description: |
  Floor-Plan Model Assembly with Reused Wall Network
---

# Floor-Plan Model Assembly with Reused Wall Network

## Purpose
Assemble floor-plan models by reusing a precomputed wall network and room boundaries for subsequent operations like door positioning, floor slabs, and wall openings

## When to Use
When wall axes (`wall_axes`) and split axes (`split_axes`) are available, and a connected wall network and room boundaries are required as prerequisites for downstream operations

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `split_axes` from intersection processing
- [reuse skill: wall-network-and-room-boundary-generation | when: wall axes available | provides: wall network and room boundaries]

## Workflow
1. Generate connected wall network and room boundaries using [reuse skill: wall-network-and-room-boundary-generation]
2. Construct wall footprints (`build_wall_footprints`) from the wall network
3. Extrude walls to full height (`extrude_walls`) to create `wall_solids`
4. Resolve door positions (`resolve_door_positions`) using `wall_solids`
5. Cut openings in walls (`cut_openings`) based on resolved door positions
6. Build floor slabs (`build_floor_slabs`) using `room_boundaries` as spatial constraints
7. Confirm presence of both `floor_slabs` and `walls_with_openings` in confirmed inventory before final publication

## Verification
- Confirm `wall_network` and `room_boundaries` are present from the reused skill
- Validate `wall_solids` is available before resolving door positions
- Ensure `walls_with_openings` and `floor_slabs` are confirmed prior to publication

## Constraints / Guardrails
- Requires valid `wall_axes` and `split_axes` inputs
- Cannot proceed without prior wall network generation
- Outputs are prerequisites for door positioning, floor slabs, and wall openings

## Output
- `floor_slabs` (room-specific floor structures)
- `walls_with_openings` (wall solids with scheduled openings)
