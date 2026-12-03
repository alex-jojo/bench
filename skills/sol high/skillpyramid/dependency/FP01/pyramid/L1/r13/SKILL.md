---
name: dependency-fp01-r13
description: |
  Use the R13 evidence to distinguish successful wall processing from readiness to publish door positions.
---

# FP01 R13: Wall Processing and Door Positions

## Purpose
Choose processing that serves the requested deliverable without treating the R13 wall-processing sequence as a prerequisite for door resolution.

## When to Use
Use when planning an FP01 door-position work order or assessing what the R13 run establishes about wall-processing dependencies.

## Inputs / Expected Context
- The requested deliverable, its acceptance artifacts, and the work order’s `starting_stock`.
- R13 began with `source_sheets`, `assembled_plan`, `east_metric`, and `west_metric`.

## Workflow
1. Work backward from the required artifacts. For a door-position order, reuse `door_positions` if supplied. If it is missing, `resolve_door_positions` is its named producer; establish that operation’s prerequisites before proposing it.
2. [reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory tracking and single-action processing and publication checks]

## Verification
- **R13 steps 1–4:** `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` completed. `metric_mosaic` was absent throughout, so it was not required for those operations under the recorded conditions.
- **R13 step 5:** The confirmed inventory contained `wall_footprints` but not the required `door_positions`. The `publish` call was rejected and ended the order without voiding the candidate.

## Constraints / Guardrails
R13 does not show that `assembled_plan` alone suffices, that every preceding output was necessary, or that the wall-processing sequence is required for door resolution. R13 never called `resolve_door_positions`, so its prerequisites—including whether `wall_footprints` or `metric_mosaic` is needed—remain untested.

## Output
A deliverable-specific action choice that reuses supplied artifacts and does not mistake `wall_footprints` for `door_positions`.
