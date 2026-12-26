# Floor-Plan Model Completion with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a floor-plan model with scheduled door openings using calibrated sheets and sequential processing, ensuring all required outputs are confirmed in the inventory.

## Possible Strategies
1. **Calibrate Assembled Plan**: Use `calibrate_mosaic` to align the assembled plan with metric standards.
2. **Resolve Door Positions**: Apply `resolve_door_positions` to locate door openings in model coordinates.
3. **Cut Wall Openings**: Execute `cut_openings` to create door openings in wall solids.
4. **Build Structural Elements**: Sequence `build_wall_footprints` → `extrude_walls` → `wall_solids` for wall structures.
5. **Trace Room Boundaries**: Use `trace_rooms` to define room boundaries.
6. **Build Floor Slabs**: Apply `build_floor_slabs` to complete floor structures.
7. **Final Validation**: Confirm all outputs are present before publishing.

## Retrieved Lessons
- **Sequential Processing**: Follow the order outlined in `floor-plan-model-construction-sequence` to ensure irreversible steps are applied correctly.
- **Resource Management**: Track work units and calls strictly (starting with 12 work units and 14 calls).
- **Door Integration**: Use `resolve_door_positions` and `cut_openings` to ensure door openings are correctly placed and validated.

## Execution Checklist
1. **Calibrate Assembled Plan**:
   - Use `calibrate_mosaic` to align the assembled plan. Confirm `metric_mosaic` is produced.
2. **Resolve Door Positions**:
   - Run `resolve_door_positions` to generate `door_positions`. Verify this output is in the inventory.
3. **Cut Wall Openings**:
   - Execute `cut_openings` to create `walls_with_openings`. Ensure this output is confirmed.
4. **Build Wall Structures**:
   - Apply `build_wall_footprints` → `extrude_walls` → `wall_solids`. Confirm `wall_solids` is present.
5. **Trace Room Boundaries**:
   - Use `trace_rooms` to generate `room_boundaries`. Validate this output is in the inventory.
6. **Build Floor Slabs**:
   - Run `build_floor_slabs` to produce `floor_slabs`. Confirm this output is confirmed.
7. **Publish Complete Model**:
   - Use `publish` only after all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `metric_mosaic`, `assembled_plan`) are confirmed in the inventory.

## Cautions
- **Avoid Repeating Steps**: Do not reuse completed operations (e.g., `weld_endpoints` after `wall_network` is formed).
- **Verify Door Openings**: Ensure `door_positions` align with `walls_with_openings` before cutting.
- **Track Resources**: Each step consumes one work unit and one call. Monitor remaining resources closely.
- **Final Validation**: `publish` is irreversible and ends the order immediately. Only execute it when all artifacts are confirmed.

Current observations and environment feedback always override this skill.