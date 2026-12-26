---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core Rules
### Deliverable: complete_model
- **Prerequisites**: `floor_slabs` and `walls_with_openings` must be in inventory.
- **floor_slabs** requires: `room_boundaries` (from `trace_rooms`) and `wall_footprints` (from `build_wall_footprints` or starting_stock).
- **walls_with_openings** requires: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`), processed via `cut_openings`.
- **Sequence**: If wall_footprints are not in starting_stock: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.
- **Exceptions**: If `assembled_plan` and `metric_mosaic` are in starting_stock, skip `stitch_sheets` and `calibrate_mosaic`.

### Deliverable: walls_with_openings
- **Mandatory path**: `extrude_walls` → `resolve_door_positions` → `cut_openings`.
- **wall_footprints** must be available (via `build_wall_footprints` or starting_stock).
- **wall_network** (from `split_intersections` → `weld_endpoints`) is required for `build_wall_footprints` if not in starting_stock.

### Deliverable: floor_slabs
- **Mandatory path**: `trace_rooms` (requires `wall_network`) → `build_floor_slabs`.
- **No dependency on wall_solids or door_positions** (see FP02/R05).

### Tool-specific Constraints
- `cut_openings` requires `wall_solids` and `door_positions` as inputs.
- `resolve_door_positions` is the **only** source of `door_positions` (FP02/R07, R13).
- `build_floor_slabs` cannot be inferred from room_boundaries or wall_footprints alone (FP02/R02, R15).
- `stitch_sheets` and `calibrate_mosaic` are redundant if `assembled_plan` and `metric_mosaic` are in starting_stock (FP02/R12, R17).

## Rejected Paths
- Skipping `extrude_walls` or `cut_openings` for walls_with_openings (FP02/R03, R10, R19).
- Assuming `door_positions` can be derived from wall_solids/wall_network without `resolve_door_positions` (FP02/R07, R13).
- Inferring `floor_slabs` from room_boundaries/wall_footprints without `build_floor_slabs` (FP02/R02, R15).

## Terminal Acceptance
- `publish` succeeds only when all deliverable components are in confirmed inventory.
- `inspect` is used to validate inventory and resolve missing prerequisites.
