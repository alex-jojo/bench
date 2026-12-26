---
name: dependency-fp01-r11
description: |
  Wall Opening Workflow Dependency with Reused Plan Preparation
---

### Wall Opening Workflow Dependency with Reused Plan Preparation

## Purpose
Generate wall openings (`walls_with_openings`) by reusing foundational plan data and executing task-specific wall geometry operations

## When to Use
When preparing wall openings after plan calibration and room boundary identification, requiring explicit wall footprint construction and door positioning

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- Assembled plan data from `plan-preparation-workflow` (assembled_plan, split_axes, wall_network, room_boundaries)

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. `build_wall_footprints` → `wall_footprints`
3. `extrude_walls` → `wall_solids`
4. `resolve_door_positions` → `door_positions`
5. `cut_openings` → `walls_with_openings`

## Verification
Confirm presence of:
- `walls_with_openings` (final output)
- `wall_solids` (from extrude_walls)
- `door_positions` (from resolve_door_positions)
- All foundational plan data from `plan-preparation-workflow`

## Constraints / Guardrails
- Requires explicit execution of `build_wall_footprints` and `extrude_walls` to generate wall geometry
- Fails if `walls_with_openings` is not explicitly produced before publication
- Cannot reuse `wall_network` as a direct substitute for `wall_footprints` in wall extrusion
- Order of operations must follow plan preparation → wall geometry → door positioning → final cutting

## Output
Wall openings ready for publication (`walls_with_openings`)
