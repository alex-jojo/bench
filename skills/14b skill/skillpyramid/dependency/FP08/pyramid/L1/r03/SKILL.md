---
name: dependency-fp08-r03
description: |
  Provisional Skill: Floor-Plan Completion Workflow with Reused Wall Network Generation
---

# Floor-Plan Completion Workflow with Reused Wall Network Generation

## Purpose
Generate a complete building model with walls and floors, reusing foundational wall network and room boundary generation

## When to Use
When preparing for door positioning, floor slab generation, or wall opening operations that require spatial boundaries

## Inputs / Expected Context
- `wall_axes` from extracted planar geometry
- `assembled_plan` with metric calibration
- `split_axes` from intersection processing
- `build_wall_footprints` (from starting_stock or generated steps)
- `extrude_walls` (from starting_stock or generated steps)

## Workflow
[reuse skill: wall-network-and-room-boundary-generation | when: wall axes and intersections are available | provides: connected wall network and room boundaries]
1. Build wall footprints (`build_wall_footprints`)
2. Extrude walls to full height (`extrude_walls`)
3. Resolve door positions in model coordinates (`resolve_door_positions`)
4. Cut scheduled openings in wall solids (`cut_openings`)

## Verification
Confirm presence of both `walls_with_openings` and `floor_slabs` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs are prerequisites for door positioning and floor slab generation

## Output
- `walls_with_openings` (wall solids with door openings)
- `floor_slabs` (room floor surfaces)
