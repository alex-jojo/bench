---
name: dependency-fp07-r09
description: |
  Ensure `cut_openings` is executed before `publish` to generate `walls_with_openings` for complete model assembly.
---

# Dependency-FP07-R09: Cut Openings Necessity

## Purpose
Validate that `cut_openings` must precede `publish` to create `walls_with_openings`, which is essential for complete model assembly.

## When to Use
When assembling a complete model requiring walls with openings, after resolving door positions and preparing the wall network.

## Inputs / Expected Context
- `door_positions` (from `resolve_door_positions`)
- `wall_solids` (from `extrude_walls`)
- `assembled_plan` (from `stitch_sheets`)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall axes and intersections are ready | provides: wall_network and room_boundaries]
2. Execute `cut_openings` to create `walls_with_openings` from `wall_solids` and `door_positions`.
3. Use `publish` to finalize the complete model, requiring `walls_with_openings` as a prerequisite.

## Verification
Confirm `walls_with_openings` is in the inventory before `publish` succeeds. Check that `wall_network_preparation` completes without errors.

## Constraints / Guardrails
- Must follow `wall-network-preparation` to ensure proper wall structure.
- Requires `wall_solids` and `door_positions` as foundational inputs.
- Cannot bypass `cut_openings` for openings in wall solids.

## Output
- `walls_with_openings` (walls with scheduled door openings)
- `complete_model` (final assembled deliverable)
