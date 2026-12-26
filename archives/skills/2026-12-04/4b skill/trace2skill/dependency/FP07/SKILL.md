---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this mandatory workflow: build_floor_slabs → extrude_walls → resolve_door_positions → stitch_sheets → calibrate_mosaic. Always verify outputs with `inspect` before publishing. Required artifacts: walls_with_openings, assembled_plan, metric_mosaic.

Use `inspect` after each operation to confirm required outputs (e.g., wall_solids for resolve_door_positions) are present in available_outputs. Never skip critical steps like extrude_walls before resolving doors.

Always check prerequisite outputs (e.g., wall_solids) before using them in downstream tasks. For example: complete extrude_walls before resolve_door_positions to ensure wall_solids exist.



### Key Principles
- Reuse confirmed outputs (e.g., `assembled_plan`, `wall_network`) to avoid redundant processing.
- Sequence operations in dependency order (e.g., `extrude_walls` → `trace_rooms` → `resolve_door_positions`).
- Confirm all required artifacts exist in the inventory before publishing.

### Workflow Steps
1. Use `inspect` to verify starting stock and confirmed outputs.
2. Apply processing in dependency order (e.g., `extrude_walls` → `trace_rooms` → `resolve_door_positions`).
3. Reuse pre-generated outputs like `wall_solids` and `room_boundaries`.
4. Finalize with `publish` only after confirming `complete_model` is in inventory.

### Verification Checklist
- [ ] All required outputs (e.g., `walls_with_openings`, `metric_mosaic`) are confirmed.
- [ ] No repeated processing of already completed steps.
- [ ] Inventory matches the target deliverable's requirements.



### Common Pitfalls
- Avoid repeating processing of already completed steps (e.g., re-extruding walls after `wall_solids` is confirmed).
- Do not skip `inspect` to check inventory before publishing.
- Ensure all dependencies (e.g., `wall_axes` for `split_intersections`) are resolved before advancing.



## Key Steps
- Always perform required processing steps even if not in starting_stock
- Verify all required outputs in available_outputs before publishing
- Avoid repeating completed operations (check episode_completed_operations)

## Verification Checklist
1. Confirm required outputs are present in available_outputs
2. Ensure no missing dependencies for deliverable
3. Validate inventory matches target state

## Required Workflow
1. Call 'resolve_door_positions' to get door positions
2. Call 'cut_openings' to generate walls_with_openings
3. Confirm 'walls_with_openings' is in available_outputs
4. Only publish when all required outputs are confirmed

## Processing Order
Follow dependencies strictly: trace_rooms → split_intersections → weld_endpoints → wall_network → wall_axes → room_boundaries → wall_solids → walls_with_openings → floor_slabs → extrude_walls → stitch_sheets → calibrate_mosaic

## Warning
Do not call publish until all required outputs are confirmed in available_outputs. Repeating operations voids the candidate.

## Output Path Check
Verify the output production path for all required deliverables. Always confirm which tools directly produce the required output. Avoid executing operations that are not directly required for the final output.

## Irreversible Failure Monitoring
Monitor for irreversible failures after each operation by checking the observation status. When in doubt, prioritize tools that produce explicitly required outputs (e.g., 'cut_openings' for 'walls_with_openings') over assumptions about workflow dependencies.
