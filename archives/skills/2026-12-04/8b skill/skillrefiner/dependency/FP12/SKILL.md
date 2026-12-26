workflow-dependency

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core dependency rules
1. **Wall network foundation**: `weld_endpoints` must precede `trace_rooms` and `build_floor_slabs`
2. **Sequential wall operations**: `extrude_walls` → `resolve_door_positions` → `cut_openings`
3. **Metric calibration**: `calibrate_east_sheet`/`calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`
4. **Critical guardrails**: `floor_slabs` and `door_positions` must be present before `publish`
5. **Intermediate validation**: All deliverables require complete dependency chains before final publication

### Failure prevention
- Explicitly block execution of `publish` without `floor_slabs`
- Prevent `cut_openings` without both `door_positions` and `wall_solids`
- Enforce `resolve_door_positions` before `cut_openings` even if `wall_solids` are available