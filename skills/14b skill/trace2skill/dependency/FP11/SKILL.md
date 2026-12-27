---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Submission Validation Protocol

Before using `publish`:
- Confirm all required deliverables are in inventory (e.g., `floor_slabs`, `walls_with_openings`, `metric_mosaic`).
- Use `inspect` to verify inventory completeness.
- Ensure no processing steps are missing that would leave dependencies unresolved.
- Skip redundant operations (e.g., `stitch_sheets`, `calibrate_mosaic`) if `assembled_plan` and `wall_network` are in starting_stock.

## Inventory Optimization Rules

- Do not repeat operations already present in starting_stock.
- Avoid `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` is available.
- Only execute `cut_openings` after `wall_solids` is confirmed in available_outputs.
- Reserve 2-3 work units for verification and avoid overcommitting across multi-phase dependencies


## Critical Workflow Patterns

1. **Calibration-Assembly Sequence**
   - Calibrate west sheet first using `calibrate_west_sheet` → produces `west_metric`
   - Calibrate east sheet using `calibrate_east_sheet` → produces `east_metric`
   - Stitch fragments via `stitch_sheets` → creates `assembled_plan`
   - Confirm both `east_metric` and `west_metric` exist before geometry extraction

2. **Wall Network Dependency Chain**
   - Process in strict order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`
   - `wall_network` is required for room tracing and door positioning

3. **Door Opening Integration**
   - Follow sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
   - Ensures openings are properly located in wall solids

4. **Floor Slab Generation**
   - Trace rooms with `trace_rooms` → produces `room_boundaries`
   - Use `room_boundaries` as input to `build_floor_slabs`
   - Room boundary detection is mandatory for slab generation


## Key Workflow Steps
1. **Map deliverables to required outputs**: Explicitly link 'room floors' to `build_floor_slabs`, 'walls with openings' to `cut_openings`, and 'door positions' to `resolve_door_positions`.
2. **Verify inventory completeness**: Use `inspect` before `publish` to confirm presence of floor_slabs, walls_with_openings, door_positions, and other required elements.
3. **Track dependencies systematically**: Maintain step-by-step inventory state tracking to identify missing components early.

## Critical Processing Order
Always complete prerequisites before dependent operations:
- `extrude_walls` (generates wall_solids) must precede `cut_openings`
- `resolve_door_positions` requires wall_solids input
- `publish` requires walls_with_openings in available_outputs

## Deliverable-Specific Processing Chains

### Walls_with_openings Deliverable
1. Execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
2. Required outputs: `walls_with_openings`, `door_positions`

### Complete_model Deliverable
1. Execute: `build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, `stitch_sheets`, `calibrate_mosaic`
2. Required outputs: `floor_slabs`, `walls_with_openings`, `metric_mosaic`

## Verification Checkpoints
- After calibration, confirm `east_metric`/`west_metric` in available_outputs
- After stitching, verify `assembled_plan` is present
- Before `trace_rooms`, ensure `wall_network` exists
- Before `publish`, validate `door_positions` and `walls_with_openings` are confirmed
- Use `inspect` to confirm all required outputs exist in available_outputs
