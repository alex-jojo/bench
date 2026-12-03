---
name: dependency-fp01-r03
description: |
  Reuse the supplied FP01 drawing to finish the verified wall route and identify the floor work still needed for a complete model.
---

# FP01: Reuse the Supplied Drawing and Finish Both Branches

## Purpose
Complete the wall branch from the supplied R03 stock without repeating drawing preparation, and account for the unfinished floor branch before submission.

## When to Use
Use this route for an FP01 floors-and-walls work order with the R03 starting stock.

## Inputs / Expected Context
R03 supplied `assembled_plan`, `east_metric`, `west_metric`, `source_sheets`, `wall_axes`, and `split_axes`. It did not supply `metric_mosaic`.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: evaluating each work-order action | provides: inventory updates and eligibility checks for single-action calls]

1. Follow the verified wall route from the supplied `split_axes`: `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. R03 steps 1–5 produced `walls_with_openings` without `metric_mosaic`.
2. Finish the floor branch before submitting a complete model. The tool descriptions suggest `trace_rooms` → `build_floor_slabs`, but R03 did not test that sequence or establish its prerequisites. Confirm those prerequisites before using the route.

## Verification
Check for `walls_with_openings` as the wall result and `floor_slabs` as the floor result. In R03 step 6, `publish` rejected the candidate and ended the order without voiding it: the last confirmed inventory had `walls_with_openings` but no `floor_slabs`. That establishes that walls alone were insufficient, not that the two artifacts alone guarantee acceptance.

## Constraints / Guardrails
The recorded wall sequence does not isolate the exact inputs to `resolve_door_positions` or prove that extrusion must precede it. The absence of `metric_mosaic` establishes that it was unnecessary for this wall route with the recorded stock, not that it is unnecessary with different stock.

## Output
`walls_with_openings` from the verified R03 route and a clear account of what remains unverified for the complete floors-and-walls deliverable.
