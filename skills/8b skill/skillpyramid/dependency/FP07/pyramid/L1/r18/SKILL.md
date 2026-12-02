---
name: dependency-fp07-r18
description: |
  Skill: Sequential Processing for Floor Slabs using shared wall network preparation
---

# Skill: Sequential Processing for Floor Slabs  
## Purpose
Generate floor slabs by first preparing a wall network and room boundaries through shared geometric operations.

## When to Use
After assembling fragmented sheets and extracting wall axes, when wall networks, footprints, and room boundaries are required as prerequisites for slab creation.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- `split_axes` (from splitting intersections)
- `wall_network` (from welding endpoints)

## Workflow
1. [reuse skill: wall-network-preparation | when: assembled_plan and wall_axes are available | provides: wall_network and room_boundaries]
2. Execute `build_floor_slabs` to generate the final floor slabs from resolved wall networks and room boundaries.

## Verification
Confirm the presence of `wall_network`, `room_boundaries`, and `floor_slabs` in the inventory after execution.

## Constraints / Guardrails
- Must execute the shared wall-network preparation sequence first; skipping it voids the slab creation.
- Requires `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network` as foundational inputs.
- Cannot be used independently of downstream tasks requiring room boundaries.

## Output
- `floor_slabs` (final floor slab structure)
