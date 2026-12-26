---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Submission Verification Checklist
Before calling `publish`, confirm all required deliverables are explicitly listed in available_outputs. Verify presence of:
- `floor_slabs`
- `walls_with_openings`
- `door_positions`
- `metric_mosaic` (if applicable)
Use `inspect` to audit remaining resources and ensure no missing artifacts in the final state.


## Validation Checkpoints
- After calibration: Verify `metric_mosaic` appears in available_outputs
- Before splitting axes: Confirm `wall_footprints` is complete
- After welding endpoints: Validate `wall_network` exists
- Before submission: Ensure `walls_with_openings`, `floor_slabs`, and `door_positions` are explicitly listed in inventory
- Never assume intermediate outputs (e.g., `room_boundaries`) satisfy deliverable requirements (e.g., `floor_slabs`)


## Processing Order Rules
Follow strict dependency chains:
1. **Structural Foundation**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls`
2. **Opening Workflow**: `resolve_door_positions` → `cut_openings`
3. **Calibration First**: `stitch_sheets` → `calibrate_east_sheet` → `calibrate_west_sheet` → `calibrate_mosaic`
4. **Floor Slabs**: `trace_rooms` → `room_boundaries` → `build_floor_slabs`
These sequences ensure geometric integrity for subsequent steps like room boundary detection and final deliverable validation.


## Inventory Reuse Protocol
Always check starting_stock first. Reuse existing artifacts like `assembled_plan`, `wall_network`, `door_positions`, and `split_axes` without reprocessing them if they match requirements. This minimizes work unit consumption and ensures consistency with prior structural data.
