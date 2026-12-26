# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using available plan data and required processing steps to meet the deliverable target.

## Possible Strategies
1. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to derive wall axes.
2. **Split Intersections**: Apply `split_intersections` to wall axes to create split axes.
3. **Weld Endpoints**: Use `weld_endpoints` to form a unified wall network.
4. **Trace Rooms**: Identify room boundaries via `trace_rooms` using the wall network.
5. **Build Floor Slabs**: Execute `build_floor_slabs` based on room boundaries.
6. **Publish**: Finalize with `publish` once all outputs are confirmed.

## Retrieved Lessons
- **Critical Dependency**: `build_floor_slabs` must follow wall network creation and room boundary tracing (from `dependency-fp03-r10` and `complete-architectural-model-assembly`).
- **Sequential Workflow**: Wall axes extraction, splitting, and welding are prerequisites for room tracing (from `dependency-fp03-r01`).
- **Validation Check**: Ensure `floor_slabs` is in `available_outputs` before submission (from `dependency-fp03-r02`).

## Execution Checklist
- **Step 1**: Confirm `assembled_plan` is available (starting_stock).  
- **Step 2**: Execute `extract_wall_axes` → Check `wall_axes` in `available_outputs`.  
- **Step 3**: Run `split_intersections` → Verify `split_axes` is present.  
- **Step 4**: Apply `weld_endpoints` → Confirm `wall_network` is generated.  
- **Step 5**: Trace rooms via `trace_rooms` → Ensure `room_boundaries` is available.  
- **Step 6**: Build floor slabs with `build_floor_slabs` → Validate `floor_slabs` in inventory.  
- **Step 7**: Use `publish` only if `floor_slabs` is confirmed and all prior steps succeeded.

## Cautions
- **Missing Prerequisites**: Skipping wall network creation or room tracing will void the candidate.  
- **Resource Limits**: 12 work units are allocated; ensure steps do not exceed this.  
- **Submission Condition**: `publish` is irreversible—only execute when `floor_slabs` is confirmed.  
- **Inventory State**: Always verify `available_outputs` before proceeding to avoid invalid actions.  

Current observations and environment feedback always override this skill.