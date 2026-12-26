---
name: dependency-fp01-r19
description: |
  Follow the verified R19 route from a supplied west calibration to a wall network without mistaking the network for the complete model.
---

# Reuse Confirmed Floor-Plan Outputs

## Purpose
Build on the supplied west calibration and use the R19 receipts to distinguish a verified wall-network route from an unverified route to the complete floor-and-wall model.

## When to Use
Use when planning an FP01 work order from R19’s starting stock or evaluating what R19 established about the wall network and the requested model.

## Inputs / Expected Context
R19 started with `source_sheets` and `west_metric`. The requested deliverable included floors and walls with scheduled openings.

## Workflow
1. Plan backward from the requested deliverable. Keep the verified route to `wall_network` separate from any further processing needed for the complete model.
2. [reuse skill: gate-actions-on-confirmed-inventory | when: proposing each work-order action | provides: inventory updates and a proceed, skip, or hold decision]
3. Reuse the supplied `west_metric`; do not recalibrate it. R19 steps 1–5 verified this route: `calibrate_east_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.
4. For the complete model, the tool descriptions point to `floor_slabs` and `walls_with_openings`. Establish their prerequisites and the full acceptance set separately; R19 did not establish either.

## Verification
The R19 receipts confirm that the five processing steps produced `wall_network` without `metric_mosaic`. The step 6 publication attempt was rejected and ended the order without voiding the candidate; 7 work units remained. The rejection does not invalidate the five successful processing steps.

## Constraints / Guardrails
R19 shows that `metric_mosaic` was not required for axis extraction or for reaching the network on this route. It does not show that both fragment calibrations are necessary for stitching, that the recorded order is unique, or that later operations can omit mosaic calibration. R19 did not test production of `floor_slabs` or `walls_with_openings` or show that those two artifacts alone are sufficient for acceptance. Do not use publication to probe readiness.

## Output
A verified route to `wall_network` from R19’s starting stock, with the remaining uncertainty about the complete deliverable made explicit.
