---
name: dependency-fp01-r07
description: |
  Provisional Skill for Door-Position Table (Instance FP01-R07)
---

# Provisional Skill for Door-Position Table (Instance FP01-R07)

## Purpose
Generate door-position data for publication, relying on a preprocessed plan foundation.

## When to Use
When the task requires resolving door positions after plan calibration and axis processing, but before final publication.

## Inputs / Expected Context
- Starting stock with `source_sheets` and at least one calibrated fragment (east_metric/west_metric)
- No prior wall network or room boundaries
- Unassembled drawing fragments requiring calibration

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Resolve door positions using processed axes and room boundaries (resolve_door_positions)
3. Confirm `door_positions` is in inventory
4. Publish final deliverable (publish)

## Verification
Confirm presence of:
- `door_positions` in inventory
- Successful execution of `resolve_door_positions`

## Constraints / Guardrails
- Must execute `plan-preparation-workflow` first to ensure required plan data
- Fails if `resolve_door_positions` cannot access `split_axes` or `room_boundaries`
- Cannot proceed without valid `assembled_plan` from the shared workflow

## Output
Door-position table ready for publication
