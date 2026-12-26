# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Prioritize foundational steps (axes → network → rooms → slabs) to ensure dependencies are met. Reuse pre-calibrated artifacts (assembled_plan, metric_mosaic) from starting_stock without reprocessing. Verify all required outputs are confirmed in available_outputs before final submission.


## Core Workflow Principles

- **Leverage Pre-Existing Inventory**: Always check starting_stock and available_outputs first. Skip operations with confirmed outputs (e.g., wall_network, assembled_plan) to avoid redundant processing and conserve work units.
- **Prioritize Structural Dependencies**: Build foundational elements first: wall footprints (build_wall_footprints) → wall extrusion (extrude_walls) → room boundaries (trace_rooms). Only then process openings (resolve_door_positions → cut_openings) and floors (build_floor_slabs).
- **Verify Inventory Completeness**: Before publishing, confirm all required deliverables (e.g., walls_with_openings, floor_slabs) are in the confirmed inventory. Use `inspect` to validate readiness.


## Critical Processing Dependencies

1. **Map prerequisites explicitly**: `walls_with_openings` requires `extrude_walls` → `cut_openings`. `wall_solids` requires `wall_network` (from `weld_endpoints`) and `wall_axes` (from `extract_wall_axes`). `metric_mosaic` requires `assembled_plan` (from `stitch_sheets`) and `east_metric`/`west_metric` (from calibration tools). `floor_slabs` must be executed before publication.
2. **Room system chain**: `build_floor_slabs` → `trace_rooms` → `split_intersections` → `weld_endpoints` (if needed).
3. **Mosaic calibration chain**: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`.


## Validation Checkpoints

Before submission:
- Confirm all target deliverables are in available_outputs using `inspect`.
- Validate processing order (e.g., no `cut_openings` without `wall_solids`).
- Check `episode_completed_operations` against deliverable requirements.
- If `walls_with_openings` is missing, execute `extrude_walls` → `cut_openings`.
- Use `inspect` after each step to track inventory state.


## Submission Validation
Before using the `publish` tool:
1. Use `inspect` to confirm all required artifacts are in available_outputs
2. Validate processing dependencies in execution order
3. Ensure no critical outputs (like `floor_slabs` or `walls_with_openings`) are missing
4. Never assume outputs are available without explicit verification


## Deliverable-Processing Mapping
Create a checklist linking each deliverable component to its required processing step:
- Room floors → `build_floor_slabs`
- Walls with openings → `cut_openings` (requires `extrude_walls` and `resolve_door_positions`)
- Assembled plan → `stitch_sheets` (requires `calibrate_east_sheet` and `calibrate_west_sheet`)


## Inventory Optimization
Check starting_stock first. Reuse available outputs like wall_footprints and wall_network to avoid redundant processing and conserve work units.


## Operational Efficiency Rules

- **Minimize Processing Chains**: Sequence operations directly toward the deliverable (e.g., build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings). Avoid unnecessary intermediate steps.
- **Reuse Positional Data**: Use pre-calculated coordinates (e.g., door_positions) as inputs for later operations to prevent redundant calculations.
- **Validate Submission Conditions Proactively**: Only call `publish` after confirming all required artifacts are present in the inventory. This avoids wasted calls and submission errors.


## Reference Materials
Read [references/dependency-chains.md](references/dependency-chains.md) for full processing flow diagrams and input/output validation rules.


## File references/dependency-chains.md

---
title: Dependency Chains Reference
---

# Processing Flow Validation Rules

## Wall System Dependencies
1. `build_wall_footprints` → `extract_wall_axes` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`

## Mosaic Calibration Chain
1. `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`

## Room System Chain
1. `build_floor_slabs` → `trace_rooms` → `split_intersections` → `weld_endpoints` (if needed)

## Validation Requirements
- `publish` requires all target deliverable components in available_outputs
- Never process `cut_openings` without first completing `extrude_walls`
- Always inspect inventory after each step

