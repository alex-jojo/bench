# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by leveraging room boundaries, wall networks, and structural alignment.

## Possible Strategies
1. **Identify Room Boundaries**: Use `trace_rooms` to extract room boundaries from the assembled plan.  
2. **Prepare Wall Network**: Apply `split_intersections` and `weld_endpoints` to define the wall network.  
3. **Construct Floor Slabs**: Execute `build_floor_slabs` to generate the required output.  

This approach ensures all prerequisites are met before finalizing the deliverable.

## Retrieved Lessons
- **`trace_rooms`**: Critical for defining room boundaries, which are required inputs for `build_floor_slabs`.  
- **`split_intersections` and `weld_endpoints`**: Necessary to create a coherent wall network for structural alignment.  
- **`build_floor_slabs`**: Directly produces the target output `floor_slabs` when applied after preparatory steps.  

## Execution Checklist
1. **Confirm Assembled Plan**: Ensure `assembled_plan` is available (from starting stock).  
2. **Split Axes**: Run `split_intersections` to divide wall axes at crossings.  
3. **Weld Endpoints**: Execute `weld_endpoints` to join coincident endpoints into a wall network.  
4. **Trace Rooms**: Use `trace_rooms` to identify room boundaries and their relationships.  
5. **Build Floor Slabs**: Apply `build_floor_slabs` to generate the final output.  
6. **Validate Inventory**: Confirm `floor_slabs` is in the confirmed inventory before publishing.  

## Cautions
- **Resource Management**: Use work units efficiently to avoid exceeding the limit (12 units).  
- **Dependency Chain**: Missing `split_intersections` or `weld_endpoints` will invalidate the wall network, preventing `trace_rooms` from functioning correctly.  
- **Inventory Completeness**: If `floor_slabs` are missing after `build_floor_slabs`, the final `publish` will fail.  
- **Calibration**: Ensure `assembled_plan` is properly calibrated to avoid misalignment in room boundaries.  

Current observations and environment feedback always override this skill.