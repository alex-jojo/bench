---
name: dependency-fp01-r12
description: |
  Produce and publish room floor slabs from two already calibrated drawing fragments using the route verified in FP01 R12.
---

# Room Floors from Calibrated Fragments

## Purpose
Reuse the existing fragment calibrations to produce room floor slabs without recalibrating the drawing.

## When to Use
Use for a room-floor order with the starting stock verified in R12.

## Inputs / Expected Context
`starting_stock` contains `source_sheets`, `east_metric`, and `west_metric`. The required publication artifact is `floor_slabs`.

## Workflow
Apply the inventory gate at each step. Use the verified route below to identify the next operation, and pass `floor_slabs` as the required artifact for publication.

[reuse skill: gate-actions-on-confirmed-inventory | when: proposing a route action or handling its receipt | provides: confirmed inventory and a proceed, skip, or hold decision]

`stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`

## Verification
R12 steps 1–7 completed this route in 7 calls and 6 work units. Each processing receipt confirmed its named output. Step 6 confirmed `floor_slabs`; step 7 returned `publication_accepted` and ended the order.

## Constraints / Guardrails
R12 needed no inspection, mosaic calibration, wall footprints, wall solids, door positioning, or opening cuts. At step 2, `extract_wall_axes` succeeded with `assembled_plan` and both fragment metrics present, but without `metric_mosaic`. This rules out a mosaic-calibration requirement for the recorded route only. It does not establish whether extraction accepts any stitched plan or depends on prior fragment calibration, whether raw sheets can instead be stitched and calibrated as a mosaic, or whether every route step is necessary with different stock.

## Output
An accepted room-floor publication containing `floor_slabs`.
