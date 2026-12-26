---
name: dependency-fp01-r05
description: |
  Wall Opening Fabrication Sequence with Reused Plan Preparation
---

# Wall Opening Fabrication Sequence

## Purpose
Generate wall openings by reusing foundational plan preparation steps and executing task-specific operations for wall fabrication.

## When to Use
When fabricating wall openings (`walls_with_openings`) from unprocessed drawing fragments, requiring plan preparation to be executed as part of the workflow.

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
2. Build wall footprints (build_wall_footprints)  
3. Extrude walls to create wall_solids (extrude_walls)  
4. Resolve door positions (resolve_door_positions)  
5. Cut openings in wall_solids (cut_openings)  

## Verification
Confirm presence of `walls_with_openings` in available_outputs after executing cut_openings.

## Constraints / Guardrails
- Requires at least one calibrated fragment (east_metric or west_metric) in starting_stock
- Must execute plan-preparation-workflow before wall footprint generation
- Fails if `wall_solids` or `door_positions` are not generated before cut_openings
- Cannot be reused if plan preparation outputs are already invalidated

## Output
Final wall structure with scheduled openings: `walls_with_openings`
