---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Checks
- **Verify prerequisites**: Confirm required inputs exist in available_outputs before using any tool. Missing prerequisites cause irreversible failures.
- **Follow sequence rules**: Process tools in dependency order (e.g., wall footprints need axis data, door positions require wall solids).
- **Validate outputs**: Always check for required artifacts like 'walls_with_openings', 'floor_slabs', and 'door_positions' before publishing. Use 'inspect' after each major step (e.g., wall_network → room_boundaries → build_floor_slabs) to confirm progress.
- **Prioritize essential tools**: Execute tools that directly produce deliverable-dependent outputs first (e.g., 'resolve_door_positions' for 'door_positions'). Avoid redundant steps like 'split_intersections' or 'weld_endpoints' unless explicitly required.
- **Prevent premature submission**: Never use 'publish' if critical outputs are missing. If an output isn't in the tool's 'produces' list, infer missing processing steps from the deliverable's requirements.

## Pre-Submission Validation
Before using `publish`, verify inventory contains:
- wall_solids (from `extrude_walls`)
- walls_with_openings (from `cut_openings`)
- room_boundaries (from `trace_rooms`)
- floor_slabs (from `build_floor_slabs`)

Check processing sequence completeness: `extrude_walls` → `cut_openings` → `resolve_door_positions`
Use `inspect` regularly to track intermediate output dependencies.

### Critical Dependency Checks
1. Verify wall_solids exists before using `cut_openings`
2. Confirm all required outputs (e.g., `walls_with_openings`, `door_positions`) are present before submission
3. Use `inspect` after major operations like `build_floor_slabs` and `extrude_walls` to validate state

## Prioritize Direct Pathways
Identify minimal operation sequences for deliverables. Focus on direct producers like `cut_openings` for `walls_with_openings`. Always check `assembled_plan`/`metric_mosaic` in starting_stock before calibrating.

### Key Workflow Principles
1. **Structural Foundations**: Build `build_wall_footprints`/`build_floor_slabs` first, then `extrude_walls` and `cut_openings`.
2. **Topological Order**: Process geometric prep (`split_intersections`, `weld_endpoints`) → spatial analysis (`trace_rooms`) → construction (`build_floor_slabs`).
3. **Calibration First**: Resolve door positions only after calibrating `metric_mosaic`.

## Key Workflow Patterns
- **Dependency chaining**: Process `build_wall_footprints` → `extrude_walls` → `cut_openings` for walls; `build_floor_slabs` → `trace_rooms` for floors.
- **Starting_stock reuse**: Prioritize pre-existing outputs like `assembled_plan`, `door_positions`, and `metric_mosaic` to avoid redundant steps.
- **Sequential construction**: Build foundational elements (`floor_slabs`, `wall_solids`) before detailed operations (`cut_openings`, `resolve_door_positions`).
- **Inventory validation**: Use `inspect` to confirm `walls_with_openings`, `floor_slabs`, and other deliverables exist before `publish`.
- **Resource checks**: Verify work units before high-cost steps like `calibrate_mosaic` or `extrude_walls`.

## Final Validation Steps
1. Ensure `available_outputs` includes all required deliverables (e.g., `walls_with_openings`, `assembled_plan`).
2. Confirm no orphaned processing steps exist (e.g., unused `split_axes` or `wall_network`).
3. Validate final output matches submission requirements via `inspect` before calling `publish`.
