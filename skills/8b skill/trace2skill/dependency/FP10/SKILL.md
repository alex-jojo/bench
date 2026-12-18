---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Processing Sequence
1. Always execute 'extrude_walls' before 'cut_openings' to generate 'walls_with_openings'.
2. Verify inventory completeness after each action using 'inspect'.
3. Follow prerequisite chains: 'build_floor_slabs' for floor slabs, 'resolve_door_positions' before 'cut_openings'.

## Processing Order
1. Build foundational elements (`build_floor_slabs`, `extrude_walls`)
2. Create openings (`cut_openings`, `resolve_door_positions`)
3. Final assembly (`stitch_sheets`, `calibrate_mosaic`)

## Validation Checklists
- Prioritize essential operations early (e.g., `resolve_door_positions` before wall modifications)
- Reuse pre-existing outputs from starting stock to avoid redundant processing
- Verify all deliverable components are present via 'inspect' before submission

### Geometric Foundation
1. Extract wall axes (`extract_wall_axes`) → split at intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to build robust wall networks incrementally.
2. Use 'assembled_plan' and 'metric_mosaic' as calibration bases. Apply 'calibrate_mosaic' only when partial alignment exists to avoid redundant processing.

### Inventory-First Approach
Structure actions to satisfy prerequisites for subsequent steps (e.g., build floors/walls before openings). Verify all required artifacts are present before using the publish tool.


## New Section

## Key Principles

### Dependency Validation
Check that all required outputs exist in available_outputs before initiating a tool call. Do not reprocess artifacts already in starting_stock.

### Sequential Execution
Proceed only after confirming each step's output is present. Use inspect to validate progress toward the target deliverable.

### Minimal Call Strategy
Reuse completed outputs whenever possible. Avoid unnecessary tool calls by directly applying pre-existing artifacts like wall_network or split_axes from starting_stock.