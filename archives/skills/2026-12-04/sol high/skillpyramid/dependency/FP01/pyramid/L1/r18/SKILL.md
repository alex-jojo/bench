---
name: dependency-fp01-r18
description: |
  Finish and publish the FP01 wall model from supplied wall axes using the verified R18 route.
---

# Finish an FP01 Wall Model from Supplied Axes

## Purpose
Build wall solids with the scheduled openings and publish the requested wall model.

## When to Use
Use this route for the R18 wall-model deliverable when the wall axes are already supplied.

## Inputs / Expected Context
R18 supplied `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, and `west_metric`. The recorded route used six work units and seven calls, including publication.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory tracking and processing and publication readiness checks]

Follow the verified R18 order: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Then use `publish` once the readiness check passes. The recorded run required no inspection.

## Verification
Each of the six processing receipts confirmed the operation’s named output and recorded one work unit spent. The `cut_openings` receipt confirmed `walls_with_openings`; the seventh call returned an accepted publication receipt.

## Constraints / Guardrails
R18 succeeded without `metric_mosaic`, `room_boundaries`, or `floor_slabs`; none was supplied or produced. This does not establish whether a mosaic is needed to obtain axes from different stock or whether the fragment calibrations were necessary rather than merely present. Door resolution succeeded after extrusion; an earlier placement was not tested. The sequence is sufficient for R18, but it does not establish the exact prerequisites of each operation or prove that no shorter route exists.

## Output
An accepted FP01 wall model with the scheduled openings cut.
