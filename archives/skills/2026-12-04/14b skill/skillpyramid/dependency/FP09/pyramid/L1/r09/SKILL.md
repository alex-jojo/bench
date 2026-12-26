---
name: dependency-fp09-r09
description: |
  Construct floor and wall elements for model completion, reusing structural base preparation
---

# Construct Floor and Wall Elements for Model Completion

## Purpose
Generate floor slabs and wall openings for model finalization, assuming structural base preparation is already completed or delegated.

## When to Use
When starting_stock includes pre-processed plan elements (e.g., `assembled_plan`, `split_axes`) but lacks final outputs like `floor_slabs` or `walls_with_openings`.

## Inputs / Expected Context
- `door_positions` (if required for wall openings)
- `wall_network` (if required for wall extrusion)

## Workflow
1. [reuse skill: process-structural-axes | when: missing structural base | provides: assembled plan and processed axes]
2. Build floor slabs using `build_floor_slabs` to produce `floor_slabs`.
3. Generate full-height wall solids via `extrude_walls` to create `wall_solids`.
4. Cut scheduled openings in walls using `cut_openings` to produce `walls_with_openings`.
5. Publish final model via `publish` when `floor_slabs` and `walls_with_openings` are confirmed.

## Verification
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before invoking `publish`.

## Constraints / Guardrails
- Structural base preparation (calibration, plan assembly, axis processing) must be completed via [reuse skill: process-structural-axes] before proceeding.
- Repeating `build_floor_slabs`, `extrude_walls`, or `cut_openings` after outputs are confirmed voids the candidate.
- `door_positions` and `wall_network` must be available in starting_stock for wall opening operations.

## Output
`complete_model` (published via `publish` when all required elements are confirmed)
