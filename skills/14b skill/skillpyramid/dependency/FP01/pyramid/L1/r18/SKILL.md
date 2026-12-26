---
name: dependency-fp01-r18
description: |
  Wall Model Construction Workflow with Reused Plan Preparation
---

# Wall Model Construction Workflow

## Purpose
Construct wall models with scheduled openings by reusing foundational plan preparation steps and adding task-specific wall geometry operations.

## When to Use
When building walls with openings from an assembled plan that requires room boundary detection and wall network formation as prerequisites.

## Inputs / Expected Context
- No prior wall footprints or openings

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Build wall footprints from wall_network (build_wall_footprints)
3. Extrude wall footprints into full-height solids (extrude_walls)
4. Resolve door positions in model coordinates (resolve_door_positions)
5. Cut openings in wall_solids (cut_openings)

## Verification
Confirm presence of:
- walls_with_openings
- All outputs from plan-preparation-workflow

## Constraints / Guardrails
- Requires plan-preparation-workflow to be completed first
- Cannot reuse if starting_stock already contains wall_solids
- Fails if wall_network is invalid or incomplete

## Output
Completed wall model with scheduled openings (walls_with_openings)
