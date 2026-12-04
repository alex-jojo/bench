---
name: dependency-fp09-r08
description: |
  Provisional Skill: Assemble Complete Model with Door Openings
---

# Assemble Complete Model with Door Openings

## Purpose
Generate a structurally complete model with floor slabs and wall openings by integrating door positioning with foundational plan preparation.

## When to Use
When a complete model requiring both floor slabs and walls with openings is needed, after the structural base (axes, plan) has been prepared.

## Inputs / Expected Context
- `floor_slabs` (from prior floor slab generation)
- `door_positions` (from door positioning logic)
- `split_axes` and `assembled_plan` (via reuse of process-structural-axes)

## Workflow
1. [reuse skill: process-structural-axes | when: structural base preparation | provides: processed axes and assembled plan]
2. Extrude walls from `wall_network` to generate `wall_solids` using `extrude_walls`.
3. Resolve door positions in model coordinates via `resolve_door_positions` to produce `door_positions`.
4. Cut openings in wall solids using `cut_openings` to generate `walls_with_openings`.
5. Confirm `walls_with_openings` and `floor_slabs` are available for final publication.

## Verification
Ensure `walls_with_openings` is present in inventory and `floor_slabs` is validated as complete. Confirm `split_axes` and `assembled_plan` are available from the reused skill.

## Constraints / Guardrails
- Must wait for `process-structural-axes` completion before extruding walls or cutting openings.
- Repeating plan preparation steps after reuse voids the candidate.

## Output
`walls_with_openings` (walls with cut openings) and `floor_slabs` (completed floor structure)
