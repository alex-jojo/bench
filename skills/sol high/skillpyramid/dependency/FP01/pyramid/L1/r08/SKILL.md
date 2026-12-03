---
name: dependency-fp01-r08
description: |
  Resume the FP01 R08 route from supplied stock and verify both model branches before publishing.
---

# FP01 R08: Reuse Stock and Finish Both Branches

## Purpose
Reuse the calibrated fragments to build the room floors and finish the walls without repeating processing or publishing a partial model.

## When to Use
Use this route when `source_sheets`, `east_metric`, and `west_metric` are supplied for a complete FP01 model.

## Inputs / Expected Context
Use the work order’s `starting_stock`, subsequent receipts, and acceptance requirements. For each proposed processing action, identify its named output and established inputs.

## Workflow
[reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory and a decision to run, skip, or hold the action]

1. Follow the route verified in R08 steps 1–7, proposing only the work still needed: `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs`.
2. Plan the remaining wall work from the tool descriptions: build wall footprints, extrude wall solids, then use the solids and resolved door positions to cut openings. R08 did not run these steps; establish their inputs before proposing each action.
3. Propose `publish` only when the complete acceptance set is known. It must include `floor_slabs` and `walls_with_openings`, plus any other artifacts required by the work order.

## Verification
R08 confirmed that `door_positions` and `floor_slabs` could be produced before any wall footprints, wall solids, or walls with openings. In step 8, publishing with slabs and door positions but no finished walls was rejected and ended the order, even though the candidate was not voided and five work units remained.

## Constraints / Guardrails
The verified sequence shows what worked, not which inputs were strictly necessary or which steps can be reordered. `metric_mosaic` was absent throughout steps 1–7, but R08 did not establish that mosaic calibration is unnecessary for the finished model. Stitching without both calibrated fragments was not tested. No successful publication was observed, so do not assume `floor_slabs` and `walls_with_openings` alone are sufficient.

## Output
A complete FP01 model submitted only after the confirmed inventory satisfies all acceptance requirements.
