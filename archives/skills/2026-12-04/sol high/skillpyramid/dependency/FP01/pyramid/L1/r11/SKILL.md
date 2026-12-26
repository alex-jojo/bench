---
name: dependency-fp01-r11
description: |
  Reuse R11’s demonstrated drawing-assembly prefix where applicable without mistaking it for a complete wall-model route.
---

# FP01 R11: Assemble the Drawing and Verify Publication Readiness

## Purpose
Reuse the processing steps demonstrated in R11 and distinguish a successfully assembled plan from a deliverable ready to publish.

## When to Use
Use this skill when planning an FP01 wall-model order from drawing fragments, including orders that already stock outputs from the R11 sequence.

## Inputs / Expected Context
The work order’s `starting_stock`, action receipts, known prerequisites for proposed operations, and acceptance requirements for the requested deliverable. R11 began with `source_sheets` alone and requested `walls_with_openings`.

## Workflow
1. For each proposed action, supply its established inputs and named output, or the complete acceptance set for publication, to the inventory gate.  
   [reuse skill: gate-actions-on-confirmed-inventory | when: proposing a work-order action or receiving its receipt | provides: confirmed inventory and a decision to proceed, skip, or hold]
2. Reuse the demonstrated prefix where it applies. In R11, `calibrate_east_sheet` added `east_metric`, `calibrate_west_sheet` then added `west_metric`, and `stitch_sheets` with both metrics present added `assembled_plan`. Each successful step cost one call and one work unit. Use stocked outputs rather than replaying the prefix.
3. Treat `assembled_plan` as an intermediate, not a publication milestone for the wall model. Determine the remaining route and complete acceptance set from the applicable work-order rules; R11 does not establish them.

## Verification
After R11’s third step, the confirmed inventory contained `source_sheets`, `east_metric`, `west_metric`, and `assembled_plan`, but not `walls_with_openings`. The step 4 publication attempt was rejected and ended the order without voiding the candidate. This shows that the inventory was insufficient for the requested wall model, not that the preceding processing failed.

## Constraints / Guardrails
The recorded sequence worked under R11’s conditions; it was not shown to be necessary or shortest. West-first calibration and stitching with fewer than two metrics were not tested. The successful stitch does not establish which inputs were necessary. R11 did not test downstream processing or establish whether `metric_mosaic` is needed or whether `walls_with_openings` alone suffices for acceptance.

## Output
An applicable assembly prefix and a clear distinction between confirmed intermediate outputs and the artifacts still needed for publication.
