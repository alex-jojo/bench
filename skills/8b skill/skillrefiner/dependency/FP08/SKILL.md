workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Critical path for walls_with_openings**: `extrude_walls` → `resolve_door_positions` → `cut_openings` (mandatory sequence)
2. **Floor slab dependency**: `trace_rooms` must precede `build_floor_slabs` (structural foundation)
3. **Wall network foundation**: `weld_endpoints` must precede `build_wall_footprints` and `extrude_walls`
4. **Calibration prerequisite**: `calibrate_mosaic` required before `resolve_door_positions`
5. **Publication guardrails**: Requires both `floor_slabs` and `walls_with_openings` in inventory
6. **Assembled plan dependency**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets`

### Failure prevention
- Explicitly verify `cut_openings` execution before any deliverable requiring `walls_with_openings`
- Mandatory `build_floor_slabs` call if `floor_slabs` missing
- Ensure `trace_rooms` completes before door-positioning workflows
- Validate `split_axes` and `wall_axes` availability for room boundary tracing