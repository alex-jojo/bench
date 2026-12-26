---
name: dependency-fp01-r01
description: |
  Complete the FP01 door-position order from R01 stock without rebuilding confirmed outputs.
---

# FP01 — Reuse Confirmed Outputs for Door-Position Orders

## Purpose
Produce and publish `door_positions` using the route validated for R01.

## When to Use
Use this route for the FP01 door-position deliverable when `starting_stock` contains `east_metric` and `source_sheets`, as in R01. Reassess the route if the stock or deliverable differs.

## Inputs / Expected Context
- R01 starting stock: `east_metric` and `source_sheets`.
- Required publication artifact: `door_positions`.

## Workflow
1. Plan backward from `door_positions`. For each proposed action, supply its requirements to the inventory gate: the named output and established inputs for processing, or the complete acceptance set for publication.  
   [reuse skill: gate-actions-on-confirmed-inventory | when: before each work-order action | provides: confirmed-inventory checks for processing and publication]
2. Follow the recorded R01 route for the missing outputs: `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`.
3. Propose `publish` through the same gate once `door_positions` is confirmed.

## Verification
In R01, each processing receipt confirmed the operation’s named output, and `publish` was accepted with `door_positions` in the confirmed inventory. The run used six work units and seven calls, with no inspection.

## Constraints / Guardrails
R01 did not need `calibrate_mosaic`: `metric_mosaic` was absent when `extract_wall_axes` succeeded and remained absent in the last confirmed inventory before acceptance. The wall-solid, opening-cut, and room/floor branches were also unnecessary.

The run establishes that the route is sufficient for R01, not that it is minimal or that every preceding output is a prerequisite. It does not establish whether stitching requires both calibrated fragments, whether `resolve_door_positions` specifically requires `wall_network`, or whether different stock would require mosaic calibration.

## Output
An accepted FP01 door-position deliverable.
