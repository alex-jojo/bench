---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Checks
- Always verify deliverable requirements against available tools(outputs)
- Use `inspect` to confirm inventory completeness before `publish`
- Floor slabs, door_positions, walls_with_openings, and metric_mosaic are mandatory components
- Follow sequence: calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → extrude_walls → cut_openings → resolve_door_positions → walls_with_openings
- Pre-submission checklist: validate floor_slabs, walls_with_openings, door_positions, and metric_mosaic exist
- Avoid irrelevant steps; trace explicit tool dependencies
- Confirm processing chains are complete before executing `publish`

### Dependency Chains
The required output sequence is: `source_sheets` → `assembled_plan` → `wall_axes` → `wall_network` → `extrude_walls` → `wall_solids` → `cut_openings` → `walls_with_openings`. Always verify prerequisites exist before executing tools.

### Best Practices
- **Calibration First**: Calibrate east (`calibrate_east_sheet`) and west (`calibrate_west_sheet`) fragments separately before stitching (`stitch_sheets`) to ensure metric consistency
- **Core-First Processing**: Complete foundational elements first (e.g., `split_intersections` → `weld_endpoints` → `extrude_walls`) before specialized operations
- **Leverage Starting Stock**: Use pre-existing outputs like `assembled_plan` and `wall_network` directly; avoid redundant processing
- **Validation Checkpoints**: Run `inspect` after critical operations like `cut_openings` and before `publish` to confirm all required outputs (e.g., `walls_with_openings`, `door_positions`) are present
- **Deferred Submission**: Only use `publish` when the exact deliverable (e.g., `floor_slabs`, `door_positions`) is confirmed in the inventory via `inspect`
