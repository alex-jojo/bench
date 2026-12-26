---
name: dependency-fp01-r12
description: |
  Room Floor Slab Generation Workflow with Plan Preparation Delegation
---

# Room Floor Slab Generation Workflow

## Purpose
Generate room floor slabs by leveraging pre-prepared plan data (room boundaries, wall networks) from the Plan Preparation Workflow.

## When to Use
When generating floor slabs after completing plan calibration, axis processing, and room boundary detection.

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Build room floor slabs using prepared room boundaries (build_floor_slabs)

## Verification
Confirm presence of:
- floor_slabs
- room_boundaries (from plan-preparation-workflow)

## Constraints / Guardrails
- Must be executed after plan-preparation-workflow completes successfully
- Requires room_boundaries as prerequisite input
- Fails if build_floor_slabs produces invalid geometry

## Output
Room floor slabs (floor_slabs) aligned with prepared plan data
