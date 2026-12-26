---
name: dependency-fp01-r10
description: |
  Use the verified R10 route to complete and publish a stocked floor-plan model.
---

# FP01 — Complete a Stocked Floor-Plan Model

## Purpose
Complete the `complete_model` work order from R10’s supplied geometry without rebuilding stocked artifacts.

## When to Use
Use this route when the requested deliverable is `complete_model` and the starting stock matches R10.

## Inputs / Expected Context
- R10 starting stock: `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, `wall_network`, and `wall_footprints`.
- Publication artifacts for this route: `floor_slabs` and `walls_with_openings`.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each route action and after its receipt | provides: confirmed inventory tracking and single-action checks for processing and publication]

Use the verified R10 sequence for the missing outputs:

1. `extrude_walls` → `wall_solids`
2. `resolve_door_positions` → `door_positions`
3. `cut_openings` → `walls_with_openings`
4. `trace_rooms` → `room_boundaries`
5. `build_floor_slabs` → `floor_slabs`
6. `publish` using both publication artifacts listed above as the acceptance set.

## Verification
In R10, steps 1–5 each added the named output, and step 6 accepted publication: **six calls and five work units**, with no inspection or repeated processing.

## Constraints / Guardrails
- `metric_mosaic` was absent throughout R10, so it was not needed for this route or its acceptance. The run does not show which stocked artifacts made mosaic calibration unnecessary or whether it is needed with different stock.
- Extrusion succeeded before door positions existed. Door resolution was therefore not a prerequisite for extrusion in R10; the reverse order was not tested.
- Room tracing succeeded after openings were cut. The run does not establish whether earlier geometry would also suffice.
- The sequence proves sufficiency, not the exact prerequisites, whether publication would accept either final artifact alone, or whether a shorter route exists.

## Output
An accepted `complete_model` publication with `floor_slabs` and `walls_with_openings`.
