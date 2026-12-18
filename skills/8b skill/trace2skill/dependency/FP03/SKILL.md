---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify inventory completeness with `inspect` before `publish`. Follow the full processing chain: execute all required steps even if indirect, validate output existence explicitly, and confirm all deliverable components are present.

Before using the publish tool, verify that:
1. All required deliverable outputs are in available_outputs
2. The complete processing sequence has been executed
3. No prerequisite operations were skipped

Failure to meet these conditions will result in invalid submissions.

### Critical Workflow Checks
- **Verify required outputs**: Confirm all deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`, etc.) are in `available_outputs` before `publish`. Use `inspect` to validate inventory completeness.
- **Follow processing sequences**: Execute tools in correct order (e.g., `extrude_walls` → `cut_openings` for openings). Never assume dependencies are implicitly handled.
- **Validate prerequisites**: Check for required inputs (e.g., `walls_with_openings`) before steps like `resolve_door_positions`.
- **Avoid premature submission**: Complete full processing chains and explicitly generate critical outputs through valid steps.

Calibrate both fragments using `calibrate_east_sheet` and `calibrate_west_sheet` before assembling. Check existing outputs like `east_metric` and `west_metric` before calibrating to avoid redundancy. Verify east/west metric fragments exist before stitching sheets.

Process spatial data in sequence: register sheets → extract wall axes → split intersections → weld endpoints → extrude walls → trace rooms → resolve door positions → cut openings. This ensures progressive refinement from global to local features.

Before each operation, verify all required inputs are in inventory. Confirm previous operations in the sequence have completed. Use `inspect` regularly to validate inventory completeness and avoid redundant processing.

Reuse pre-existing outputs from starting_stock like `assembled_plan` and `wall_network` whenever possible. Prioritize operations that create foundational elements (e.g., walls, door positions) over non-essential steps. Inspect inventory thoroughly before submission to confirm all deliverable dependencies are present.


## Learning objective

## Core Workflow Patterns

- **Dependency Validation**: Check that all required inputs exist in available_outputs before executing a tool.
- **Execution Order**: Process in this sequence: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`.
- **Submission Check**: Use `inspect` to confirm all deliverable components are present before calling `publish`.

### Critical Workflow Steps
1. **Spatial Foundation First**: Process wall axes and network before room tracing to ensure accurate spatial relationships.
2. **Reuse Starting Stock**: Build directly on provided assets like `assembled_plan` and `wall_axes` to minimize redundant operations.
3. **Validation Checkpoints**: Confirm all required inputs (e.g., `room_boundaries`) are present before calling construction tools like `build_floor_slabs`.

## Workflow Dependency Guidelines

1. **Foundation First**: Build floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) before any specialized operations.
2. **Integrate Functionality Early**: Resolve door positions (`resolve_door_positions`) before cutting openings to ensure alignment.
3. **Sequential Dependencies**: Verify each operation's output is available before proceeding (e.g., `extrude_walls` → `cut_openings`).
4. **Validation Check**: Use `inspect` after critical steps to confirm inventory state before proceeding.