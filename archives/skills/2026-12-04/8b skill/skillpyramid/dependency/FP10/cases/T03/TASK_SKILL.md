# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using existing wall network data and deliver the required output through the publish tool.

## Possible Strategies
1. Confirm wall network completeness from starting stock
2. Trace room boundaries to identify enclosed spaces
3. Construct floor slabs using room boundaries
4. Validate floor slab output meets delivery requirements
5. Submit the final deliverable via publish

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular operation sequencing ensures critical steps (wall network → room boundaries → floor slabs) are executed in the correct order
- **dependency-fp10-r04**: Floor slabs are a precondition for model completion; omission leads to publication rejection
- **dependency-fp10-r10**: Floor-plan completion requires trace_rooms before build_floor_slabs to establish room boundaries

## Execution Checklist
1. **Confirm Wall Network**: Use `inspect` to verify `wall_network` is in starting stock
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` from `wall_network`
3. **Build Floor Slabs**: Run `build_floor_slabs` with `room_boundaries` as input to produce `floor_slabs`
4. **Validate Output**: Inspect inventory to confirm `floor_slabs` is present
5. **Submit Deliverable**: Use `publish` when `floor_slabs` is in confirmed inventory

## Cautions
- **Critical Dependency**: Requires `wall_network` from starting stock; cannot proceed without it
- **Order Sensitivity**: Must trace rooms before constructing floor slabs; skipping trace_rooms causes publication failure
- **No Redundancy**: Avoid repeating operations like `weld_endpoints` or `split_intersections` as they are already in starting stock
- **Submission Condition**: Only use `publish` when `floor_slabs` is confirmed in inventory

Current observations and environment feedback always override this skill.