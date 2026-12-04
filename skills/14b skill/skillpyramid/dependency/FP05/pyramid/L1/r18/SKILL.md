---
name: dependency-fp05-r18
description: |
  Provisional Skill: Room Floor Slab Generation Workflow
---

# Room Floor Slab Generation Workflow

## Purpose
Generate floor slabs for enclosed rooms by reusing a pre-prepared wall network and executing room boundary tracing.

## When to Use
When producing floor slabs for rooms after wall network preparation is complete.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `split_axes` and `wall_axes` (from prior processing)
- `east_metric` and `west_metric` (from calibration)

## Workflow
1. [reuse skill: wall-network-preparation | when: assembled_plan is available | provides: wall_network]
2. Generate wall footprints using `build_wall_footprints`
3. Identify room boundaries with `trace_rooms`
4. Construct floor slabs via `build_floor_slabs`

## Verification
Confirm `floor_slabs` is present in available_outputs after execution

## Constraints / Guardrails
- Must be executed after wall-network-preparation completes successfully
- Cannot be rerun after completion (single-use processing)
- Requires valid `assembled_plan` with aligned fragments

## Output
`floor_slabs` (floor geometry for enclosed rooms)
