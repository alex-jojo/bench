---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Validation Checklist
1. Inspect `available_outputs` to identify missing components before critical operations.
2. Execute processing in dependency-validated order (e.g., axes → walls → openings).
3. Final verification: Ensure all required artifacts are in confirmed inventory before using `publish`.

## Submission Requirements
- Only use `publish` when confirmed inventory includes all required deliverables (e.g., `walls_with_openings`, `door_positions`, `floor_slabs`)
- Verify `available_outputs` matches target specification
- Prioritize deliverable-related steps; avoid non-essential operations

## Key Workflows and Strategies
### Critical Sequences
- **Fragment Calibration**: Calibrate east (`calibrate_east_sheet`) and west (`calibrate_west_sheet`) fragments first to establish a unified coordinate system. Assemble with `stitch_sheets` before proceeding.
- **Wall Processing Order**: Extract axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), then trace rooms (`trace_rooms`) to build accurate spatial relationships.

### Core Strategies
- **Dependency-Driven Processing**: Build walls (`build_wall_footprints` → `extrude_walls`) before resolving door positions (`resolve_door_positions`) and cutting openings (`cut_openings`).
- **Inventory Optimization**: Always verify `available_outputs` first; reuse preexisting artifacts like `assembled_plan` and `wall_network` to avoid redundant operations.
- **Validation Checkpoints**: Confirm all required deliverable components (e.g., `walls_with_openings`, `floor_slabs`) are present before publishing. Use `inspect` after major steps to validate progress.

### Critical Workflow Patterns
1. **Dependency Hierarchy**: Process in this order: `split_intersections` → `weld_endpoints` → `trace_rooms` → `cut_openings` → `resolve_door_positions`. This ensures prerequisites are complete before dependent operations.
2. **Inventory Reuse**: Always inspect `available_outputs` before acting. Reuse existing artifacts like `wall_axes`, `assembled_plan`, and `floor_slabs` to avoid redundant processing.
3. **Validation Required**: Confirm all deliverable components (e.g., `floor_slabs`, `walls_with_openings`) are in inventory before using `publish`. Premature submission causes order termination.

## Recommended Workflow Patterns
- **Establish spatial boundaries first**: Trace rooms early to create a structural framework for alignment.
- **Build sequentially**: Progress from floor slabs → walls → openings to maintain geometric consistency.
- **Reuse calibrated fragments**: Leverage pre-calibrated east/west sheets to avoid redundant processing.
