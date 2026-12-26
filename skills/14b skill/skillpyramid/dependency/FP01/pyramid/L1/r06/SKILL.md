---
name: dependency-fp01-r06
description: |
  Floor Slab Delivery Workflow with Reused Plan Preparation
---

# Floor Slab Delivery Workflow

## Purpose
Generate floor slabs by reusing a shared plan preparation workflow and executing task-specific final steps.

## When to Use
When delivering floor slabs as a standalone deliverable, requiring plan preparation as a prerequisite.

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
[reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
1. Use outputs from `plan-preparation-workflow` (`room_boundaries`) to execute `build_floor_slabs`.
2. Confirm `floor_slabs` in inventory before invoking `publish`.

## Verification
Confirm presence of:
- `floor_slabs` (output of `build_floor_slabs`)
- `room_boundaries` (from shared workflow)

## Constraints / Guardrails
- Must be executed after `plan-preparation-workflow` completes successfully
- Cannot be reused if starting_stock already contains `floor_slabs`
- Fails if `plan-preparation-workflow` produces invalid `room_boundaries`

## Output
- Generated floor slabs (`floor_slabs`)
- Published deliverable (via `publish` tool)
