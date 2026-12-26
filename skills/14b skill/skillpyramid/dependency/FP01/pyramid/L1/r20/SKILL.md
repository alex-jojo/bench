---
name: dependency-fp01-r20
description: |
  Room Floor Slab Delivery Workflow (reusing plan preparation)
---

# Room Floor Slab Delivery Workflow

## Purpose
Generate floor slabs for rooms by reusing preprocessed plan data (room boundaries) from the shared plan preparation workflow.

## When to Use
When delivering `floor_slabs` as a final output, assuming plan preparation (calibration, axis processing, room tracing) has already been completed.

## Inputs / Expected Context
- Starting stock containing:
  - At least one calibrated fragment (east_metric/west_metric)
  - Unassembled drawing fragments (source_sheets)

## Workflow
1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]
2. Use `room_boundaries` from shared workflow to define room geometries
3. Execute `build_floor_slabs` to generate final deliverable

## Verification
Confirm presence of:
- `floor_slabs` (target deliverable)
- All outputs from plan-preparation-workflow (assembled_plan, split_axes, wall_network, room_boundaries)

## Constraints / Guardrails
- Requires completion of plan-preparation-workflow first
- Cannot be reused if starting_stock already contains all required outputs
- Fails if room_boundaries are invalid or incomplete

## Output
- `floor_slabs` (room floor slab geometry)
