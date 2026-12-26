---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Key Strategies
- **Prioritize Direct Dependencies**: Focus on processing steps that directly contribute to the target output.
- **Leverage Starting Stock Outputs**: Always check starting_stock first. Never reprocess completed outputs (e.g., `wall_footprints`, `wall_network`).
- **Chain Operations Logically**: Execute operations in an order that satisfies input dependencies for downstream tools.


## Dependency Validation and Logical Chaining
- Process operations in an order that satisfies input dependencies for downstream tools (e.g., generate `wall_solids` before resolving door positions).
- Focus only on processing steps that directly contribute to the target output. Avoid unnecessary operations like `trace_rooms` if not required.
- Chain operations logically to match physical construction logic: base geometry (`extrude_walls`) before modifications (`cut_openings`).


## Submission Validation
Before publishing, explicitly confirm all deliverable components (e.g., `floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`) are present in the final inventory. Use `inspect` to validate completeness. Only use `publish` when all required artifacts are confirmed in available_outputs.


## Inventory Reuse and Management
Prioritize using outputs already present in starting_stock. Inspect available_outputs first to avoid redundant processing. Reuse `wall_axes`, `split_axes`, and `wall_network` when available. Always check starting_stock for pre-existing structural data (e.g., `wall_network`) before initiating new processing.


## Structural Assembly Sequence
Follow this order: 1) `extract_wall_axes` → 2) `split_intersections` → 3) `weld_endpoints` → 4) `extrude_walls` → 5) `trace_rooms` → 6) `build_floor_slabs` → 7) `resolve_door_positions` → 8) `cut_openings`. Build foundational elements (floors, walls) first, then add details like openings. Generate `wall_solids` via `extrude_walls` before resolving door positions for `cut_openings`.


## Prioritize Calibration
Always execute `calibrate_mosaic` first to establish a consistent coordinate system. Reuse pre-calibrated assets like `assembled_plan`, `metric_mosaic`, and `split_axes` from starting_stock when available to avoid redundant calibration steps.
