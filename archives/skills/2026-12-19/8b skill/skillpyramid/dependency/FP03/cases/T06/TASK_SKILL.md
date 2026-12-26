# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using sequential processing dependencies, ensuring all required artifacts are available before publication.

## Possible Strategies
1. **Assemble Plan**: Stitch east/west metric sheets into a unified plan.  
2. **Extract Wall Axes**: Derive wall axes from the assembled plan.  
3. **Split Axes**: Break axes at intersections to prepare for network formation.  
4. **Weld Endpoints**: Join coincident endpoints to form a wall network.  
5. **Trace Rooms**: Identify room boundaries for spatial context.  
6. **Resolve Positions**: Locate door openings using wall network and room boundaries.  
7. **Publish**: Export the final deliverable once all dependencies are met.  

## Retrieved Lessons
- **Dependency Chain**: `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions` (from dependency-fp03-r03).  
- **Order Sensitivity**: Skipping steps (e.g., `trace_rooms` before `weld_endpoints`) voids the candidate (from dependency-fp03-r09).  
- **Pre-Publish Check**: `resolve_door_positions` must execute before `publish` to ensure `door_positions` is in inventory (from dependency-fp03-r15).  

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` on `east_metric` and `west_metric` to produce `assembled_plan`.  
2. **Extract Axes**: Apply `extract_wall_axes` to `assembled_plan` for `wall_axes`.  
3. **Split Axes**: Use `split_intersections` on `wall_axes` to generate `split_axes`.  
4. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` to form `wall_network`.  
5. **Trace Rooms**: Run `trace_rooms` on `assembled_plan` to obtain `room_boundaries`.  
6. **Resolve Positions**: Call `resolve_door_positions` with `wall_network` and `room_boundaries` to produce `door_positions`.  
7. **Publish**: Use `publish` once `door_positions` is confirmed in inventory.  

## Cautions
- Missing any dependency (e.g., `wall_network`, `room_boundaries`) will void the candidate.  
- Repeating steps (e.g., `resolve_door_positions` after `door_positions` is generated) ends the order.  
- Limited work units (12) require efficient sequencing; prioritize critical dependencies first.  
- The `publish` tool requires all outputs (`door_positions`) to be present; incomplete inventories fail submission.  

Current observations and environment feedback always override this skill.