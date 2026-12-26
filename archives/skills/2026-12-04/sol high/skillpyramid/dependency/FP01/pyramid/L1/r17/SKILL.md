---
name: dependency-fp01-r17
description: |
  Reuse R17’s confirmed floor-plan outputs and distinguish the verified route from untested prerequisites for the wall-opening deliverable.
---

# FP01 — Reuse R17 Floor-Plan Outputs

## Purpose
Use R17’s verified processing route where it applies, without mistaking `split_axes` for a completed wall-opening deliverable.

## When to Use
Use for FP01 work orders with R17’s starting stock, or when interpreting what the R17 run establishes about processing dependencies.

## Inputs / Expected Context
R17 started with `east_metric` and `source_sheets`. Plan backward from the current order’s acceptance requirements. For the wall-opening deliverable, `walls_with_openings` is required; R17 did not establish whether it is sufficient on its own.

## Workflow
1. Use the verified R17 sequence to identify the next needed step: `calibrate_west_sheet` produced `west_metric`, `stitch_sheets` produced `assembled_plan`, `extract_wall_axes` produced `wall_axes`, and `split_intersections` produced `split_axes` (steps 1–4).
2. Pass each proposed action and its established requirements to the inventory gate.  
   [reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory updates and a proceed, skip, or hold decision]
3. If the route reaches `split_axes`, establish the remaining dependencies before continuing. The tool names suggest building the wall network, footprints, and solids, then cutting openings once door positions are resolved. R17 did not verify those dependencies or their legal order.

## Verification
All four processing steps succeeded without `metric_mosaic` in the confirmed inventory under R17’s conditions. Both fragment metrics were present at stitching; stitching with either one missing was not tested. Axis extraction succeeded with `assembled_plan` and both fragment metrics present, so the run does not isolate which inputs extraction requires.

## Constraints / Guardrails
A mosaic-based route and any downstream need for `metric_mosaic` remain untested. In step 5, `publish` was rejected because `walls_with_openings` was absent despite `split_axes` being present. The rejection ended the order without voiding the candidate or spending a work unit; the earlier processing still succeeded. Do not use publication to probe readiness.

## Output
Reuse the verified route through `split_axes` as applicable. Continue only on established dependencies, and publish only after the complete acceptance set is confirmed.
