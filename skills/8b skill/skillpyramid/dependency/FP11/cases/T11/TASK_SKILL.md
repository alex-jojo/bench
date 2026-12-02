# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for all enclosed rooms using calibrated plan data and spatial relationships.

## Possible Strategies
1. **Sequential Processing**: 
   - Use `inspect` to verify starting stock includes `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`
   - Extract wall axes (`extract_wall_axes`) from assembled plan
   - Split axes at intersections (`split_intersections`)
   - Weld endpoints into wall network (`weld_endpoints`)
   - Trace rooms to identify boundaries (`trace_rooms`)
   - Build floor slabs using room boundaries (`build_floor_slabs`)

2. **Dependency Validation**:
   - Confirm `wall_network` is created before room boundary detection
   - Ensure `room_boundaries` exist before slab construction
   - Verify all required outputs are in inventory before submission

## Retrieved Lessons
- **Wall Network Dependency**: `weld_endpoints` must precede `trace_rooms` (from dependency-fp11-r13)
- **Calibration Requirement**: `assembled_plan` and metric calibration (`east_metric`, `west_metric`) are prerequisites (from dependency-fp11-r07)
- **Sequential Construction**: `trace_rooms → build_floor_slabs` is a critical path (from dependency-fp11-r14)

## Execution Checklist
1. **Initial Inspection**: 
   - Use `inspect` to confirm `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets` are available
   - Verify work units (12 remaining) and calls (14 remaining) are sufficient

2. **Wall Network Construction**: 
   - If `wall_axes` not present: `extract_wall_axes`
   - If `split_axes` not present: `split_intersections`
   - Execute `weld_endpoints` to create `wall_network`

3. **Room Boundary Detection**: 
   - Execute `trace_rooms` to produce `room_boundaries`
   - Confirm `room_boundaries` is in inventory

4. **Floor Slab Generation**: 
   - Execute `build_floor_slabs` using `room_boundaries` as input
   - Verify `floor_slabs` is produced

5. **Final Submission**: 
   - Use `publish` only when `floor_slabs` is confirmed in inventory
   - Ensure all required outputs are present before submission

## Cautions
- **Missing Preprocessing**: Without `wall_network` or `room_boundaries`, `build_floor_slabs` will fail
- **Resource Limits**: Monitor work units (12 available) and calls (14 available)
- **Inventory Validation**: Always use `inspect` before critical operations to confirm prerequisites
- **Submission Requirements**: `floor_slabs` must be the only required output; missing it will trigger rejection

Current observations and environment feedback always override this skill.