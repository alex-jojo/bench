# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Assemble Fragments First
Prioritize calibrating drawing fragments before assembly. Execute `calibrate_west_sheet` and `calibrate_east_sheet` before `stitch_sheets` to ensure geometric alignment of the assembled plan. This creates a unified reference frame for all geometry operations.

## Critical Verification Requirements
1. **Dependency validation**: Use `inspect` to confirm all deliverable prerequisites (e.g., `walls_with_openings` requires `extrude_walls` → `cut_openings`) are present in available_outputs before submission.
2. **Output mapping**: Explicitly link deliverables to tools (e.g., `door_positions` → `resolve_door_positions`, `metric_mosaic` → `calibrate_mosaic`).
3. **Processing order enforcement**: Follow inferred dependencies (e.g., `trace_rooms` → `room_boundaries` → `build_floor_slabs`, `wall_axes` → `split_axes` → `wall_network`).
4. **Starting_stock audit**: Verify task goals against initial inventory to identify missing outputs requiring new processing.


## Geometric Dependency Sequence
Follow this dependency chain: 1) Generate `wall_network` via `weld_endpoints`, 2) Derive `room_boundaries` from `wall_network`, 3) Use `room_boundaries` as input for `build_floor_slabs`. Validate intermediate outputs like `wall_solids` before final steps.


## Processing Order Guidelines

Prioritize foundational elements first: build wall footprints (`build_wall_footprints`), extrude into solids (`extrude_walls`), and split axes (`split_axes`) before modifying with openings or resolving room boundaries. Follow this sequence: `split_axes` → `weld_endpoints` (wall_network) → `room_boundaries` → `build_floor_slabs`. Avoid invalid operations on incomplete geometry.

Use pre-processed structural components from `starting_stock` (e.g., `wall_axes`, `split_axes`) directly via `weld_endpoints` to avoid redundant calibration. Resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`) to ensure alignment with the assembled plan.

## Wall Geometry Pipeline

Process wall geometry in this fixed sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints`. This ensures topological consistency for room boundary detection and door placement.

## Room-Building Dependency Chain

Prioritize foundational operations: `extrude_walls` → `trace_rooms` → `build_floor_slabs`. Dependent tasks like `cut_openings` require completed `wall_solids`. Always process prerequisites before derived outputs to ensure compatibility between artifacts.

## Inventory Reuse Strategy

Before executing any tool, verify if its output exists in starting_stock or available_outputs. Skip processing steps whose outputs are already confirmed (e.g., bypass `calibrate_mosaic` if `metric_mosaic` is preloaded). Explicitly check starting_stock for pre-existing assets and avoid reprocessing items already in inventory.

## Inventory Verification and Submission Validation

Before publishing, confirm all required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are explicitly present in `available_outputs`. Use `inspect` to validate inventory completeness and avoid premature submission. Map deliverables to immediate prerequisites: `floor_slabs` → `room_boundaries`, `walls_with_openings` → `door_positions`.

After each processing step, check `available_outputs`. Call `publish` immediately when deliverable criteria are met (e.g., `floor_slabs` appears in inventory), without waiting for unnecessary intermediate steps.


## Submission Validation Checkpoint
Only invoke `publish` when the target output is explicitly listed in available_outputs. Confirm all required artifacts for acceptance are present to avoid premature submission failures. See [Submission Validation Guide](references/submit-validation.md) for detailed submission readiness checks.

## Submission Protocol

Only call `publish` when:
1. All required_output fields are satisfied (e.g., `complete_model` requires both `floor_slabs` and `walls_with_openings`)
2. `inspect` confirms no missing dependencies in available_outputs
3. All calibration steps (east/west sheets → mosaic) are complete
4. Structural elements follow processing order: `trace_rooms` → `build_floor_slabs`, `extrude_walls` → `cut_openings`

## File references/submit-validation.md

# Submission Validation Guide
Check the following before publishing:
1. All deliverable components are in available_outputs
2. Required dependencies are fully resolved
3. No redundant processing steps remain

