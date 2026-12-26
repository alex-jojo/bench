

```markdown
# Floor-Plan Completion Workflow Skill

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments. Use `stitch_sheets` to merge into `assembled_plan`.
2. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
3. **Refine Wall Network**: 
   - Use `split_intersections` to split axes at crossings (`split_axes`).
   - Apply `weld_endpoints` to join coincident endpoints (`wall_network`).
4. **Extrude Walls**: Execute `extrude_walls` to create `wall_solids`.
5. **Resolve Door Positions**: Use `resolve_door_positions` (requires `wall_network`) to generate `door_positions`.
6. **Cut Openings**: Run `cut_openings` (requires `wall_solids` and `door_positions`) to produce `walls_with_openings`.
7. **Trace Rooms**: Use `trace_rooms` (requires `wall_network`) to generate `room_boundaries`.
8. **Build Floor Slabs**: Execute `build_floor_slabs` (requires `room_boundaries` and `wall_solids`) to create `floor_slabs`.
9. **Publish**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed in inventory.

## Conditional Rules
- **Calibration Dependency**: `stitch_sheets` must precede `extract_wall_axes` to ensure aligned coordinates.
- **Wall Network Requirement**: `resolve_door_positions` and `trace_rooms` depend on `wall_network` (from `weld_endpoints`).
- **Extrusion Precedence**: `extrude_walls` must occur before `cut_openings` and `resolve_door_positions` to generate `wall_solids`.
- **Floor Slab Prerequisite**: `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_solids`.
- **Submission Validation**: `publish` is valid only if all deliverables are present in inventory and no steps were skipped.

## Unresolved Cases
- **Alternative Order**: Could `resolve_door_positions` precede `extrude_walls`? Evidence from R05 and R07 rules this out, as `cut_openings` depends on `wall_solids`.
- **Tool Redundancy**: Is `split_intersections` always necessary? R02 and R14 suggest it is required for wall network formation, but untested in other contexts.
- **Floor Slab Alternatives**: Could `floor_slabs` be generated without `trace_rooms`? R12 and R20 confirm `trace_rooms` is mandatory for room boundaries.
- **Door Position Independence**: Could `resolve_door_positions` work without `wall_network`? R01 and R16 confirm `wall_network` is critical for this step.

## Key Constraints
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls`) voids the workflow.
- **Inventory Dependency**: Missing intermediate outputs (e.g., `wall_solids`) prevent downstream steps (e.g., `cut_openings`).
- **Submission Finality**: `publish` ends the order; incomplete inventories result in rejection.
```