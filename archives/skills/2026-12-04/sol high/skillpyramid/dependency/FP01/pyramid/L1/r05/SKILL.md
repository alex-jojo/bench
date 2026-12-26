---
name: dependency-fp01-r05
description: |
  Deliver walls with scheduled openings using the verified FP01 R05 route when the starting inventory matches.
---

# FP01 R05: Deliver Walls With Scheduled Openings

## Purpose
Reuse the supplied wall and room geometry to produce and publish `walls_with_openings`.

## When to Use
Use this route for the FP01 work order requesting walls with scheduled openings under the verified R05 starting conditions.

## Inputs / Expected Context
The verified `starting_stock` contained `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, `wall_network`, and `room_boundaries`.

## Workflow
1. Use the verified route: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
2. Before each proposed action and after its receipt, apply the inventory gate. Use the matching starting stock and confirmed route outputs as evidence for the next processing step, and provide the work order’s acceptance requirements for publication.
   [reuse skill: gate-actions-on-confirmed-inventory | when: proposing a route action or receiving its receipt | provides: confirmed inventory and a decision to proceed, skip, or hold]

## Verification
The R05 processing receipts confirmed `wall_footprints`, `wall_solids`, `door_positions`, and `walls_with_openings` in that order. Publication was accepted after `walls_with_openings` appeared. The run used five calls and four work units.

## Constraints / Guardrails
- Neither `metric_mosaic` nor `floor_slabs` appeared in the successful R05 inventory. Do not add those branches to this route or assume they are unnecessary for other stocks or deliverables.
- Resolving door positions after extrusion worked; the run does not establish that extrusion must come first.
- The assembled plan, both fragment calibrations, and the existing wall and room geometry were present together. The run does not isolate individual prerequisites, establish the earlier calibration and stitching order, or prove that no shorter route exists.

## Output
An accepted publication of walls with scheduled openings.
