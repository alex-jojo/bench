---
name: dependency-fp01-r16
description: |
  Follow the verified FP01 route from supplied wall axes to a published door-position table.
---

# Reuse Confirmed Stock for Door-Position Orders

## Purpose
Produce the door-position table from the supplied R16 stock without adding processing that the recorded route did not need.

## When to Use
Use this route when the requested deliverable is the door-position table and the supplied stock matches the recorded R16 starting inventory.

## Inputs / Expected Context
R16 supplied `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, and `wall_axes`. This list describes the starting stock, not a proven set of prerequisites for door resolution.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: evaluating each proposed R16 action | provides: inventory tracking and single-action checks for processing and publication]

The verified R16 route was:
1. `split_intersections` added `split_axes`.
2. `weld_endpoints` added `wall_network`.
3. `resolve_door_positions` added `door_positions`.
4. `publish` accepted the door-position table.

## Verification
The recorded run produced `split_axes`, `wall_network`, and `door_positions` in that order. The publication receipt confirmed acceptance on call 4, after three work units.

## Constraints / Guardrails
No `metric_mosaic`, room boundaries, slabs, wall footprints, wall solids, or cut openings were present before publication. None was needed for the recorded route and deliverable.

Splitting and then welding was sufficient with this stock. The run does not prove either step is mandatory or that four calls is the minimum. Resolving directly from the starting stock or after splitting alone was not tested. The run does not isolate which supplied artifacts door resolution requires or establish the order in which those artifacts were produced.

## Output
An accepted door-position table.
