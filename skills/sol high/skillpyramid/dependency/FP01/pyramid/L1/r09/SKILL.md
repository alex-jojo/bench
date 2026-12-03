---
name: dependency-fp01-r09
description: |
  Complete an FP01 floor-plan model from the R09 starting inventory using the verified seven-call route.
---

# Complete a Floor-Plan Model from R09 Stock

## Purpose
Build the floor slabs and walls with scheduled openings, then publish them as `complete_model`.

## When to Use
Use the verified R09 route when the requested deliverable is `complete_model` and the supplied inventory matches the stock below.

## Inputs / Expected Context
R09 starts with `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network`. Publication requires `floor_slabs` and `walls_with_openings`; it does not require a literal `complete_model` artifact in inventory.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed work-order action and after its receipt | provides: confirmed inventory updates and a decision to proceed, skip, or hold]

Propose the following actions in the verified R09 order. Supply the gate with each producer’s named output and established inputs, and with both acceptance artifacts for `publish`.

`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `publish`

For a different inventory, use the gate to decide which producers can be skipped. Do not assume the recorded route establishes prerequisites or ordering for other starting inventories.

## Verification
In R09, the first six receipts confirmed `wall_footprints`, `wall_solids`, `door_positions`, `walls_with_openings`, `room_boundaries`, and `floor_slabs`, respectively. The seventh receipt confirmed acceptance of `complete_model`. The run used seven calls and six work units.

## Constraints / Guardrails
Each attempted action costs one call, and each applied processing operation costs one work unit. R09 shows that `metric_mosaic` was not needed for this stock and deliverable, and that openings could be cut before rooms were traced. It does not show how the supplied sheets were prepared, whether both fragment calibrations are needed elsewhere, whether `trace_rooms` can run on the supplied wall network alone, or whether `resolve_door_positions` can run before extrusion. Seven calls is the verified route length, not proof that every step is indispensable.

## Output
An accepted `complete_model` publication backed by `floor_slabs` and `walls_with_openings`.
