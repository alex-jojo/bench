---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Avoid Redundant Processing
- Do not use `assembled_plan`/`metric_mosaic` unless required
- Confirm dependencies via `inspect` before processing
- Follow verified sequence: `extrude_walls` → `resolve_door_positions` → `cut_openings`



## New Section

## Workflow Optimization Strategies
1. **Check starting_stock first**: Verify available_outputs in step 1 to skip redundant processing (e.g., floor_slabs already present). Use `inspect` if initial state is unclear.
2. **Order-dependent processing**: Resolve door positions (`resolve_door_positions`) before cutting wall openings (`cut_openings`) to ensure geometric accuracy.
3. **Submit immediately after final artifact**: Use `publish` as soon as all required deliverables (e.g., `walls_with_openings` + starting_stock items) are confirmed in available_outputs.
## Submission Requirements
Before publishing, confirm inventory contains:
- `floor_slabs`
- `walls_with_openings`
- `wall_network`
- `room_boundaries`
- `door_positions`
All prerequisites for `complete_model` must be explicitly present.

## Submission Validation
Only call `publish` when all required deliverables are confirmed in available_outputs. Use `inspect` to validate inventory completeness before submission.


## Initial Inventory Verification
Verify starting_stock contains:
- `assembled_plan`
- `split_axes`
- `wall_axes`
- `wall_network`
Skip redundant steps if these are already present:
- `stitch_sheets`
- `calibrate_east_sheet/west_sheet`
- `extract_wall_axes` (if `wall_axes` exists)

## Inventory Verification Checkpoint
Before processing, use `inspect` to check starting_stock for:
- `assembled_plan` and `split_axes` (skip calibration/stitching if present)
- Pre-existing outputs like `floor_slabs` or `walls_with_openings` to avoid redundant work


## Calibration Sequence
Always execute `calibrate_mosaic` first to produce `metric_mosaic` from `assembled_plan` before any axis extraction operations.

## Critical Processing Sequences
Follow these exact workflows:
1. **Wall Openings**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (produces 'walls_with_openings')
2. **Floor Slabs**: `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (produces 'floor_slabs')
3. **Dependency Rule**: `resolve_door_positions` must precede `cut_openings` for geometric accuracy


## Processing Dependency Checks

1. **Verify Output Dependencies**: Confirm all required deliverables are explicitly producible by available tools using current inventory.
2. **Track Processing Requirements**: Maintain a dependency graph mapping deliverables to required steps (e.g., `walls_with_openings` → `extrude_walls` → `cut_openings`).
3. **Validate Inventory**: Use `inspect` before submission to verify required outputs (e.g., `floor_slabs`, `door_positions`) are in `available_outputs`.

## Critical Processing Rules

1. **Verify Prerequisites Before Execution**
   - Always check that required inputs exist in available_outputs before invoking a tool.
   - Example: resolve_door_positions requires wall_solids from extrude_walls.

2. **Follow Output Generation Pathways**
   - Map required outputs to their full production chains:
     - walls_with_openings ← cut_openings ← extrude_walls
     - door_positions ← resolve_door_positions ← wall_solids

3. **Use Inspection for Inventory Validation**
   - Call inspect after key operations to confirm outputs like wall_solids, wall_network, and door_positions are present and complete.
