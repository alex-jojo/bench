# Build Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan as the foundation.

## Possible Strategies
1. **Confirm Assembled Plan Availability**: Use `inspect` to verify that `assembled_plan` is in the confirmed inventory.
2. **Execute Floor Slab Construction**: Apply `build_floor_slabs` to directly produce `floor_slabs` from the assembled plan.
3. **Finalize Delivery**: Use `publish` only after confirming `floor_slabs` is in the inventory.

## Retrieved Lessons
- **Sequential Tool Application**: Use `build_floor_slabs` directly after confirming `assembled_plan` is available, as no prior wall processing is required.
- **Room Boundary Alignment**: Rely on `assembled_plan` to provide room boundaries, eliminating the need for `trace_rooms` or `weld_endpoints`.

## Execution Checklist
1. **Inspect Inventory**: 
   - Use `inspect` to confirm `assembled_plan` is in `available_outputs`.
   - Verify no irreversible failures or missing prerequisites.
2. **Build Floor Slabs**:
   - Execute `build_floor_slabs` to generate `floor_slabs`.
   - Ensure this tool is the only required step, as `assembled_plan` contains all necessary room boundaries.
3. **Publish Deliverable**:
   - Use `publish` only when `floor_slabs` is confirmed in the inventory.
   - Avoid repeating completed steps (e.g., `build_floor_slabs`).

## Cautions
- **No Prior Wall Processing**: Skip `extrude_walls`, `trace_rooms`, or `weld_endpoints` since `assembled_plan` already contains room boundaries.
- **Resource Constraints**: Ensure sufficient work units are available for `build_floor_slabs` (1 work unit required).
- **Publication Threshold**: `publish` is invalid until `floor_slabs` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.