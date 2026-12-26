---
name: dependency-fp01-r04
description: |
  Use R04’s results to plan the wall-opening deliverable from equivalent stock without assuming the untested steps will succeed.
---

# FP01 — Complete the Wall-Opening Model from Confirmed Stock

## Purpose
Produce and publish `walls_with_openings` without spending calls on room or floor outputs that cannot substitute for it.

## When to Use
Use this route when the requested deliverable is the wall-opening model and the starting stock is equivalent to R04’s.

## Inputs / Expected Context
Use the work order’s `starting_stock` and subsequent receipts. R04 had supplied `wall_footprints` and enough stock for `resolve_door_positions` to succeed.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: inventory tracking and single-action checks for processing and publication]

For equivalent stock, the provisional four-call route is:
1. Run `resolve_door_positions` to obtain `door_positions`.
2. Run `extrude_walls` on the supplied `wall_footprints` to obtain `wall_solids`.
3. Run `cut_openings` using `wall_solids` and `door_positions` to obtain `walls_with_openings`.
4. Propose `publish` once `walls_with_openings` is confirmed.

## Verification
R04 confirmed that `resolve_door_positions` produced `door_positions` without `metric_mosaic`, `wall_solids`, or room outputs. The subsequent `trace_rooms` and `build_floor_slabs` calls succeeded but did not produce `walls_with_openings`. Publication was rejected and ended the order without voiding the candidate or invalidating the successful processing steps.

## Constraints / Guardrails
R04 did not attempt extrusion or cutting, so it did not establish their exact prerequisites or demonstrate final acceptance. Establish those prerequisites before attempting either step. Do not infer that `trace_rooms` requires `door_positions` merely because it ran after door resolution.

## Output
A confirmed `walls_with_openings` artifact and an acceptance receipt if the provisional route succeeds.
