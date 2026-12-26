---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Acceptance Rules
### 1. **complete_model Deliverable Requirements**
- **Mandatory prerequisites**: 
  - `walls_with_openings` (produced by `cut_openings`) 
  - `floor_slabs` (produced by `build_floor_slabs`)
- **Failure cases**: 
  - FP04/R04: Missing `floor_slabs` despite `walls_with_openings`.
  - FP04/R18: Missing both `floor_slabs` and `walls_with_openings`.
- **Conditional steps**: 
  - `cut_openings` requires `resolve_door_positions` (FP04/R05, R14, R20) and `wall_solids` (FP04/R08).

### 2. **build_floor_slabs Prerequisites**
- **Mandatory input**: `room_boundaries` (from `trace_rooms`).
- **Failure cases**: 
  - FP04/R07: `build_floor_slabs` unexecuted despite `assembled_plan` in starting_stock.
  - FP04/R15: `room_boundaries` existed but `build_floor_slabs` was skipped.
- **Exception**: If `floor_slabs` is in starting_stock, `build_floor_slabs` is skipped (FP04/R05).

### 3. **resolve_door_positions and cut_openings**
- **Order dependency**: `resolve_door_positions` must precede `cut_openings` (FP04/R05, R14, R20).
- **Prerequisites**: 
  - `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) (FP04/R08, R13).
  - `resolve_door_positions` may require `room_boundaries` unless present in starting_stock (FP04/R01).
- **Failure cases**: 
  - FP04/R06: `resolve_door_positions` unexecuted, leading to missing `door_positions`.
  - FP04/R13: `resolve_door_positions` never invoked, causing `door_positions` absence.

### 4. **extrude_walls and wall_solids**
- **Conditional execution**: 
  - If `wall_solids` is not in starting_stock, `extrude_walls` must be executed (FP04/R05 vs R19).
- **Prerequisites**: 
  - `extrude_walls` requires `wall_footprints` (from `build_wall_footprints`) (FP04/R12, R19).

### 5. **wall_network and wall_axes**
- **Order dependency**: 
  - `weld_endpoints` (producing `wall_network`) must precede `trace_rooms` (FP04/R10).
  - `split_intersections` (producing `split_axes`) is required for `weld_endpoints` (FP04/R01, R10).

## Terminal Acceptance Conditions
- **Publication of complete_model**: 
  - Requires both `floor_slabs` and `walls_with_openings` in inventory (FP04/R10, R12, R16).
- **Publication of door_positions**: 
  - Requires `resolve_door_positions` to be executed (FP04/R01, R06).
- **Publication of floor_slabs**: 
  - Requires `build_floor_slabs` to be executed (FP04/R07, R15).

## Unresolved Dependencies
- Whether `trace_rooms` is strictly required for `build_floor_slabs` if `room_boundaries` are present in starting_stock (FP04/R15).
- Whether `wall_network` or `wall_footprints` can substitute for `room_boundaries` in `resolve_door_positions` (FP04/R08, R13).