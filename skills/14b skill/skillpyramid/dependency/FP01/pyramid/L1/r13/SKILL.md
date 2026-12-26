---
name: dependency-fp01-r13
description: |
  Door Position Calibration Workflow with Reused Plan Preparation
---

# Door Position Calibration Workflow

## Purpose
Generate door positions in model coordinates (`door_positions`) by reusing foundational plan preparation steps and executing door-specific calibration.

## When to Use
When delivering door positions requires plan calibration, axis processing, wall network formation, and wall footprint construction as prerequisites.

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Build wall footprints using the prepared wall network (build_wall_footprints)
3. Resolve door positions in model coordinates (resolve_door_positions)
4. Publish the final deliverable (publish)

## Verification
Confirm presence of:
- door_positions in available_outputs
- Successful execution of resolve_door_positions

## Constraints / Guardrails
- Must be executed after plan-preparation-workflow completes
- Fails if wall_network is invalid or door_positions cannot be resolved
- Requires explicit execution of resolve_door_positions after wall_footprints

## Output
Door positions in model coordinates (`door_positions`)
