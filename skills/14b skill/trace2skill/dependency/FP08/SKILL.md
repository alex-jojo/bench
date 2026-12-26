---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Submission Validation Checklist
Before calling `publish`, verify: (1) All required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are in available_outputs; (2) Prerequisites like `wall_network`, `split_axes`, and `room_boundaries` are confirmed via `inspect`. Avoid submissions with missing dependencies.


## Deliverable Component Mapping

Map each deliverable requirement to its dependencies:
| Deliverable Component | Required Processing |
|----------------------|---------------------|
| complete_model       | floor_slabs, walls_with_openings |
| walls_with_openings  | resolve_door_positions → cut_openings |
| room_boundaries      | trace_rooms (if required by deliverable) |


## Critical Validation Steps
### Use inspect before critical operations
1. Before `cut_openings`: Confirm `wall_solids` and `door_positions` exist in available_outputs via `inspect`
2. Before `publish`: Verify `walls_with_openings` is present and all deliverables are complete

### Dependency Mapping Checklist
- `walls_with_openings` requires: `extrude_walls` → `resolve_door_positions` → `cut_openings`
- `metric_mosaic` requires: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`
- `floor_slabs` requires: `trace_rooms` → `build_floor_slabs`
- Avoid unrelated operations like `trace_rooms` unless required for room boundary analysis.


## Dependency Chaining Protocol
Process operations in this sequence: axes preparation → wall footprints → extrusion → room analysis → door positioning → opening cuts. Ensure inputs are available before initiating dependent operations (e.g., `resolve_door_positions` must precede `cut_openings`).


## Key Workflow Principles

### Prioritize Calibration for Geometric Consistency
Always execute `calibrate_mosaic` before geometric operations (e.g., `extract_wall_axes`, `split_intersections`) to ensure a unified coordinate system.

### Structural Preparation First
Begin with foundational operations: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `trace_rooms` → `build_floor_slabs`. This creates a stable framework for subsequent steps.

### Reuse Existing Inventory Outputs
Inspect starting_stock first. Use pre-existing artifacts like `assembled_plan`, `wall_axes`, or `wall_network` without reprocessing to save work units.


## Deliverable-Tool Mapping
Explicitly map each deliverable component to its required production tool. For example, 'room floors' require the build_floor_slabs tool. Use starting_stock analysis to infer which tools must be executed based on missing outputs.


## Inventory Verification
Always use the inspect tool to confirm all required artifacts are present in the confirmed inventory before submission. The submission tool must only be used when every component of the target deliverable is explicitly listed in available_outputs.
