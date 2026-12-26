# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference: Workflow Patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed dependency diagrams and step-ordering rules.


## Validation Checkpoints
1. **Starting stock inspection**: Confirm reuse of `wall_network`, `split_axes`, or other pre-existing outputs
2. **Dependency chain verification**: Ensure all upstream operations (e.g., `extrude_walls` for `cut_openings`) complete successfully
3. **Final inventory confirmation**: Use `inspect` to verify all required artifacts (e.g., `walls_with_openings`, `metric_mosaic`) are explicitly listed in `available_outputs` before calling `publish`


## Validate Submission Conditions
- Before `publish`, confirm all required deliverables are in confirmed inventory:
  - For `walls_with_openings`: Ensure `cut_openings` completes successfully
  - For `metric_mosaic`: Verify both `calibrate_east_sheet` and `calibrate_west_sheet` succeed
  - For room-based deliverables: Confirm `trace_rooms` completes before geometry-dependent outputs
- Use `inspect` to validate inventory state if dependencies are unclear


## Chain Dependent Operations
- Execute operations in input-dependent sequences:
  1. Structural foundation: `build_wall_footprints` → `extrude_walls` → `weld_endpoints` (forms complete `wall_network`)
  2. Spatial modifiers: `resolve_door_positions` → `cut_openings` (requires completed `wall_solids`)
  3. Drawing calibration: `stitch_sheets` → `calibrate_east_sheet`/`calibrate_west_sheet` → `calibrate_mosaic`
- Verify each step's output is available for subsequent operations


## Leverage Starting Stock
- Inspect starting_stock first to identify pre-existing assets like `wall_network`, `split_axes`, and `floor_slabs`
- Explicitly reuse available_outputs listed in starting_stock to avoid redundant processing
- Focus only on missing dependencies for the target deliverable
- Use `inspect` to confirm prior completion of operations like `weld_endpoints` or `stitch_sheets`


## Structural Processing Sequence
Process walls in this order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms`. This ensures geometric dependencies are resolved before room boundary identification and downstream operations.


## Calibration Priority
Prioritize calibrating the assembled drawing using `calibrate_mosaic` before spatial analysis. This establishes a consistent coordinate system for all subsequent operations.


## File references/workflow-patterns.md

# Workflow Patterns

## Dependency Diagrams
- **Wall Construction Chain**: `extrude_walls` → `resolve_door_positions` → `cut_openings` → `walls_with_openings`
- **Floor Slab Generation**: `build_floor_slabs` → `floor_slabs`
- **Room Boundaries**: `trace_rooms` → `room_boundaries`

## Sequence Rules
- Always validate inventory with `inspect` before high-risk operations.
- Map tool outputs to deliverables explicitly using tool descriptions.

