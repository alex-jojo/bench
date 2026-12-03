---
name: dependency-fp01-r20
description: |
  Follow the verified FP01 R20 route to publish floor slabs from the recorded starting stock.
---

# FP01 R20 — Room-Floor Work Order

## Purpose
Produce and publish `floor_slabs` by reusing the drawing and wall-axis outputs already supplied in R20.

## When to Use
Use this route for the `floor_slabs` deliverable with the starting stock listed below.

## Inputs / Expected Context
R20 started with `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, and `split_axes`.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each work-order action and after its receipt | provides: inventory tracking and checks for processing and publication]

Follow the recorded sequence:
1. Run `weld_endpoints` to produce `wall_network`.
2. Run `trace_rooms` to produce `room_boundaries`.
3. Run `build_floor_slabs` to produce `floor_slabs`.
4. Run `publish` for the `floor_slabs` deliverable.

## Verification
In R20, the first three receipts confirmed `wall_network`, `room_boundaries`, and `floor_slabs`, respectively. The fourth receipt confirmed publication was accepted. The run used four calls and three work units, with no inspection.

## Constraints / Guardrails
`metric_mosaic` and the wall-solid and opening outputs were absent through the last processing receipt, yet publication succeeded. They were not required for this recorded route; that does not establish requirements for other starting stocks or deliverables.

Both sheet calibrations were already stocked. R20 does not show whether either was necessary, whether mosaic calibration could substitute, or which other stocked artifacts each operation actually needs. No steps were skipped or reordered, so the run verifies the sequence but not its strict dependencies or absolute minimality.

## Output
An accepted publication of the `floor_slabs` deliverable.
