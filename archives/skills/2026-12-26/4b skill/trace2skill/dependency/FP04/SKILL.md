---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Ensure calibration is first: calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → cut_openings → build_wall_footprints → build_floor_slabs. Always check available_outputs before processing.

Reuse starting_stock outputs like assembled_plan, metric_mosaic, and source_sheets. Avoid reprocessing completed operations. Validate wall_axes and split_axes before extruding walls. Confirm floor_slabs, wall_solids, and door_positions exist before submission.

Follow this sequence: 1) Calibrate fragments (east/west) and mosaic 2) Process walls → resolve door positions → cut openings 3) Verify all required outputs in inventory before publishing.

REQUIRED STEPS: calibrate_east_sheet, calibrate_west_sheet, calibrate_mosaic, resolve_door_positions, cut_openings, stitch_sheets

PUBLICATION CHECKLIST: confirm complete_model, door_positions, metric_mosaic, assembled_plan in available_outputs before using publish

Always call `stitch_sheets` to combine fragments even if `assembled_plan` is present in starting_stock. Verify all preexisting outputs against required deliverables before proceeding with new processing steps.

After each processing step, inspect available_outputs to confirm required artifacts like `complete_model` are generated before submission.

Use `inspect` to verify inventory completeness before submission. Do not skip critical processing steps that are explicitly required to generate the target output.

Follow this tool sequence: extrude_walls → resolve_door_positions → cut_openings → build_wall_footprints → build_floor_slabs. Always validate `walls_with_openings` exists in available_outputs before using `publish`.

Leverage existing outputs like `wall_network` and `door_positions` to avoid redundant processing. Check inventory after each operation. Submit only when floor_slabs, wall_solids, and door_positions are confirmed in available_outputs.
