---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Key Workflow Principles
- **Dependency Resolution**: Verify prerequisite outputs (e.g., `wall_network` before `room_boundaries`) are available before dependent processing.
- **Output Utilization**: Reuse pre-existing artifacts like `assembled_plan` and `split_axes` to avoid redundant calculations.
- **Timely Submission**: Submit deliverables immediately after generation (e.g., `floor_slabs`) to preserve work units.

## Critical Dependencies
1. **Fragment Calibration First**: Calibrate east/west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) before assembly to establish a unified coordinate system.
2. **Structured Wall Processing**: Extract axes (`extract_wall_axes`), split intersections (`split_intersections`), weld endpoints (`weld_endpoints`), then trace rooms (`trace_rooms`).
3. **Core Construction Sequence**: Build foundational elements first: `build_wall_footprints` → `extrude_walls` → `build_floor_slabs` before transformative operations.
4. **Opening Integration**: Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) after primary structures.

## Validation Checkpoints
- Confirm `assembled_plan` and `wall_network` exist before resolving door positions
- Verify coordinate systems match across fragments before extracting wall axes
- Ensure `walls_with_openings` is present before submission
- Use `inspect` to confirm all required outputs (e.g., `floor_slabs`, `walls_with_openings`) are present before `publish`
- Validate dependencies explicitly (e.g., `extrude_walls` → `cut_openings`)

## Submission Requirements
1. **Verify outputs**: Cross-check available_outputs against deliverable requirements before using `publish`
2. **Strict sequence**: Execute `resolve_door_positions` to generate `door_positions` before submission
3. **Inventory check**: Use `inspect` to confirm all required artifacts are present
4. **Pre-submission validation**: Ensure all deliverable artifacts match task target and no redundant processing occurred
