---
name: dependency-fp01-r14
description: |
  Replay the verified FP01 R14 route to publish walls with scheduled openings.
---

# FP01 R14: Publish Walls with Scheduled Openings

## Purpose
Produce `walls_with_openings` from the R14 starting stock and publish the requested deliverable.

## When to Use
Use this route when the requested deliverable is walls with scheduled openings and the starting stock matches R14.

## Inputs / Expected Context
- R14 starting stock: `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`.
- The work order’s acceptance requirements for the requested deliverable.

## Workflow
Use the following steps as the verified R14 route. For each proposed action, supply its established inputs and named output, or the work order’s complete acceptance artifact set for `publish`.

[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: inventory tracking and processing or publication readiness checks]

`extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`

## Verification
In R14, each of the seven processing receipts confirmed its named output, ending with `walls_with_openings`. The eighth call returned `publication_accepted`. The run used seven work units and did not inspect, calibrate the mosaic, trace rooms, or build floor slabs.

## Constraints / Guardrails
`metric_mosaic` was absent from every confirmed R14 inventory, so it was not needed for extraction or publication on this route. The run does not establish that `assembled_plan` alone is sufficient: extraction may depend on either or both sheet calibrations, another supplied artifact, or a combination. It also does not show that every intermediate is mandatory, that door positions cannot be resolved earlier, or that eight calls is a universal minimum.

## Output
An accepted publication of the walls-with-scheduled-openings deliverable.
