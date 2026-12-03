---
name: dependency-fp01-r02
description: |
  Follow the verified FP01 route for building room floors from source sheets with the west fragment already calibrated.
---

# Build Room Floors from Partial Calibration

## Purpose
Build and publish room floor slabs using the route verified in FP01 run R02.

## When to Use
Use this route when the requested deliverable is room floors and the work order starts with `source_sheets` and `west_metric`, as in R02.

## Inputs / Expected Context
- R02 starting stock: `source_sheets` and `west_metric`.
- Requested deliverable: room floors.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory updates and checks for single-action calls, processing, and publication]

Follow the verified R02 sequence, applying the gate at each step:

1. `calibrate_east_sheet`
2. `stitch_sheets`
3. `extract_wall_axes`
4. `split_intersections`
5. `weld_endpoints`
6. `trace_rooms`
7. `build_floor_slabs`
8. `publish`

The recorded route used seven work units and eight calls, with no inspection or west recalibration.

## Verification
In R02, step 7 confirmed `floor_slabs` and step 8 returned an acceptance receipt for `publish`. Use the full confirmed inventory to assess publication readiness; the presence of `floor_slabs` alone does not establish it.

## Constraints / Guardrails
- Under R02 conditions, `metric_mosaic` was absent at both axis extraction and accepted room-floor publication, so it was not required for either. Wall footprints, wall solids, and opening artifacts were also absent at acceptance.
- The route is sufficient, not proven shortest. R02 does not establish whether stitching can succeed without both fragment calibrations, exactly which earlier artifacts the later tools require, or whether a mosaic-based route would work.
- Acceptance with all route intermediates present does not establish that `floor_slabs` alone would suffice in a different inventory.

## Output
Confirmed `floor_slabs` and an acceptance receipt for the room-floor publication.
