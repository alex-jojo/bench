---
name: dependency-fp01-r14
description: |
  Wall Model Construction Workflow with Reused Plan Preparation
---

# Wall Model Construction Workflow

## Purpose
Construct wall models with openings by reusing shared plan preparation steps and adding task-specific wall operations.

## When to Use
When building wall models with openings from pre-calibrated fragments, requiring wall network formation and final geometry cuts.

## Inputs / Expected Context
- Starting stock with east_metric and west_metric
- No prior wall network or room boundaries
- No existing walls_with_openings

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Build wall footprints (build_wall_footprints) to establish base geometry
3. Extrude walls (extrude_walls) to create full-height solids
4. Resolve door positions (resolve_door_positions) to map openings
5. Cut openings (cut_openings) to finalize wall geometry

## Verification
Confirm presence of:
- walls_with_openings
- All outputs from plan-preparation-workflow (assembled_plan, split_axes, wall_network, room_boundaries)

## Constraints / Guardrails
- Must be executed after plan-preparation-workflow completes successfully
- Cannot be reused if starting_stock already contains walls_with_openings
- Fails if wall network formation produces invalid geometry

## Output
Finalized wall model with openings (walls_with_openings) and all plan preparation outputs
