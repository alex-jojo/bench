---
name: dependency-fp01-r06
description: |
  Use the verified R06 route to reach wall axes and distinguish it from the untested continuation to room floors.
---

# FP01 — Plan the R06 Room-Floor Route

## Purpose
Reuse the confirmed R06 processing route without mistaking an intermediate wall-axis output for a publishable room-floor deliverable.

## When to Use
When planning a room-floor work order with R06 starting stock or using the recorded R06 run as evidence for a similar order.

## Inputs / Expected Context
R06 started with `east_metric` and `source_sheets`. The requested deliverable explicitly required `floor_slabs`.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: evaluating each proposed R06 action | provides: inventory updates and single-action checks for processing and publication]

1. Use the verified R06 route: `calibrate_west_sheet` added `west_metric`, `stitch_sheets` added `assembled_plan`, and `extract_wall_axes` added `wall_axes`.
2. Treat `wall_axes` as an intermediate result. The tool descriptions suggest `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` as a possible continuation. Establish its prerequisites and the complete acceptance requirements before acting on that suggestion.

## Verification
None of the three successful processing receipts listed `metric_mosaic`, so mosaic calibration was not needed for stitching or axis extraction under the recorded R06 conditions. At step 4, `publish` was rejected because `floor_slabs` was missing. The rejection closed the order without voiding the candidate; the earlier processing had succeeded.

## Constraints / Guardrails
R06 does not establish that both sheet calibrations are necessary, that another route is shorter, or that mosaic calibration can be skipped with different starting stock. It did not test the proposed room-floor continuation, establish its exact prerequisites, or show that `floor_slabs` alone is sufficient for acceptance.

## Output
A verified route through `wall_axes` and a clear account of what remains unverified before the room-floor deliverable can be published.
