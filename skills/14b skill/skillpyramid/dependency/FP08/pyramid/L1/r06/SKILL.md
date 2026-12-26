---
name: dependency-fp08-r06
description: |
  Provisional Skill: Wall Model Assembly Workflow with Reuse
---

# Wall Model Assembly Workflow with Reuse

## Purpose
Assemble wall models with openings by reusing pre-generated wall networks and room boundaries

## When to Use
When constructing walls with openings after generating structural networks and room definitions

## Inputs / Expected Context
- `assembled_plan` with metric calibration
- `wall_axes` from extracted planar geometry
- `split_axes` from intersection processing

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: structural axes available | provides: connected wall framework]
2. Generate full-height wall solids from the connected wall network (`extrude_walls`)
3. Locate scheduled openings in model coordinates (`resolve_door_positions`)
4. Cut openings in the wall solids to create final wall configuration (`cut_openings`)

## Verification
Confirm presence of `walls_with_openings` in confirmed inventory

## Constraints / Guardrails
- Requires metric calibration through `assembled_plan`
- Cannot proceed without valid `wall_axes` input
- Outputs depend on successful wall network generation and door positioning

## Output
- `walls_with_openings` (final wall configuration with scheduled openings)
