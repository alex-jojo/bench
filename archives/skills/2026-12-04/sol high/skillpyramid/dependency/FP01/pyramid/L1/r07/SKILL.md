---
name: dependency-fp01-r07
description: |
  Use the FP01 R07 run to plan missing processing without assuming untested prerequisites for door positioning.
---

# Plan and Publish FP01 R07

## Purpose
Use the recorded R07 run to identify a proven processing sequence and avoid publishing before the required `door_positions` output is present.

## When to Use
Use for an FP01 door-position work order when the R07 starting stock or recorded processing sequence is relevant.

## Inputs / Expected Context
R07 started with `source_sheets` and `west_metric`. The current work order supplies its own starting stock and acceptance requirements. `door_positions` was explicitly required in R07.

## Workflow
1. Plan only the missing processing needed for the requested deliverable. Use the R07 sequence as evidence of what worked from that stock, not as a list of mandatory steps.
2. [reuse skill: gate-actions-on-confirmed-inventory | when: choosing or issuing the next work-order action | provides: confirmed inventory tracking and single-action checks for processing and publication]
3. In R07, `calibrate_east_sheet` added `east_metric`, `stitch_sheets` added `assembled_plan`, `extract_wall_axes` added `wall_axes`, and `split_intersections` added `split_axes`. Each action succeeded with the inventory available at that step.
4. If `door_positions` is missing, identify the prerequisites for its declared producer, `resolve_door_positions`, before proposing it. R07 never called the resolver.

## Verification
R07 had `split_axes` but lacked `door_positions` at submission. `publish` rejected and ended the order without voiding the candidate. Verify that `door_positions` and every other required acceptance artifact are confirmed before submitting.

## Constraints / Guardrails
`metric_mosaic` was absent when extraction and splitting succeeded, so neither action required it under the observed conditions. R07 did not test whether stitching could run with fewer inputs or whether door positioning needed every step in the recorded sequence. The publication rejection does not establish whether the resolver could have run from the final inventory, could have run earlier, or needs `metric_mosaic`, `wall_network`, or another input.

## Output
 An inventory-grounded plan that uses the proven R07 steps where needed and holds publication until all required artifacts are confirmed.
