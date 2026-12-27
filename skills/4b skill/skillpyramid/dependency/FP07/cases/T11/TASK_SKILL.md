# Floor-Plan Floor-Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required processing steps.

## Possible Strategies
1. **Trace Room Boundaries**: Use the assembled plan to identify room boundaries.
2. **Build Floor Slabs**: Generate floor slabs based on traced room boundaries.
3. **Validate Outputs**: Ensure all required artifacts are confirmed in the inventory before publication.

## Retrieved Lessons
- **floor-plan-model-construction**: Sequences wall network creation, room boundary tracing, and floor slab generation.
- **dependency-fp07-r13**: Confirms that `trace_rooms` and `build_floor_slabs` reliably produce `floor_slabs` when dependencies are met.

## Execution Checklist
1. **Inspect Inventory**: Verify `assembled_plan` and other starting stock items are available.
2. **Weld Endpoints**: Join wall axes into a continuous network (`weld_endpoints`).
3. **Trace Rooms**: Extract room boundaries from the wall network (`trace_rooms`).
4. **Build Floor Slabs**: Generate floor slabs using room boundaries (`build_floor_slabs`).
5. **Publish**: Confirm `floor_slabs` is in the inventory and call `publish`.

## Cautions
- Ensure room boundaries are accurately traced to avoid structural errors.
- Do not repeat processing steps (e.g., `weld_endpoints` is single-use).
- Verify all required outputs (`floor_slabs`, `room_boundaries`) are confirmed before publication.
- If `trace_rooms` fails, recheck wall network alignment or adjust input data.

Current observations and environment feedback always override this skill.