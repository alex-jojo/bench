# Floor-Plan Floor-Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required tools, ensuring spatial coherence and compliance with the work order's constraints.

## Possible Strategies
1. **Extract Room Boundaries**: Use the `trace_rooms` tool to identify enclosed rooms and their boundaries from the `assembled_plan`.
2. **Generate Floor Slabs**: Apply the `build_floor_slabs` tool to produce floor slabs based on the defined room boundaries.
3. **Confirm and Publish**: Verify that `floor_slabs` is in the confirmed inventory and execute `publish` to finalize the deliverable.

## Retrieved Lessons
- **Sequence-Based Assembly**: Follow the order of wall preparation (extract_wall_axes, split_intersections, weld_endpoints) and room tracing (trace_rooms) before generating floor slabs.
- **Prerequisite Checks**: Ensure `room_boundaries` are explicitly defined before invoking `build_floor_slabs`.
- **Resource Efficiency**: Reuse `assembled_plan` and calibrated fragments (`east_metric`, `west_metric`) to avoid redundant processing.

## Execution Checklist
1. **Inspect Inventory**: Confirm `assembled_plan` and `room_boundaries` are available. If `room_boundaries` are missing:
   - Run `trace_rooms` to extract room boundaries.
2. **Build Floor Slabs**: Execute `build_floor_slabs` using the confirmed `room_boundaries`.
3. **Verify Outputs**: Ensure `floor_slabs` is in the confirmed inventory.
4. **Publish**: Use `publish` to submit the deliverable only when all required artifacts are confirmed.

## Cautions
- **Order Dependency**: `build_floor_slabs` requires `room_boundaries` to be explicitly defined. Skipping `trace_rooms` voids the candidate.
- **Resource Constraints**: Work units and release candidates are limited; avoid unnecessary steps.
- **Calibration**: Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are optional if `assembled_plan` is already valid.
- **Single-Use Rule**: Repeating completed operations (e.g., `trace_rooms` after it’s been run) voids the candidate.

Current observations and environment feedback always override this skill.