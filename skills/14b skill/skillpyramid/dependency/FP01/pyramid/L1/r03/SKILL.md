---
name: dependency-fp01-r03
description: |
  Floor Slab Dependency for Model Completion with Local Plan Preparation Reuse
---

# Floor Slab Dependency for Model Completion

## Purpose
Ensure `build_floor_slabs` is executed after `walls_with_openings` are prepared, with plan preparation steps directly integrated as a local reusable operation.

## When to Use
When delivering `complete_model` (room floors and walls with door openings), after plan preparation steps have been completed.

## Inputs / Expected Context
- `walls_with_openings` produced by `cut_openings` (requires wall_network from plan preparation)
- [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Execute `cut_openings` to produce `walls_with_openings`
3. Execute `build_floor_slabs` after `walls_with_openings` are available

## Verification
Confirm presence of:
- `walls_with_openings` (from `cut_openings`)
- `floor_slabs` (from `build_floor_slabs`)

## Constraints / Guardrails
- Must be executed after `plan-preparation-workflow` completes successfully
- `build_floor_slabs` cannot proceed without `walls_with_openings`
- Fails if plan preparation workflow produces invalid metrics or incomplete outputs

## Output
`floor_slabs` (room floors) as part of `complete_model` deliverable
