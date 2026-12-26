# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using preprocessed architectural data, ensuring the deliverable `door_positions` is generated and confirmed.

## Possible Strategies
1. **Verify Input Availability**: Confirm that `split_axes` and `wall_network` are already processed (from starting stock).  
2. **Execute Door Position Resolution**: Apply the `resolve_door_positions` tool to map openings to model coordinates.  
3. **Confirm Output Availability**: Use `inspect` to verify `door_positions` is in the inventory before publishing.  

## Retrieved Lessons
- **floor-plan-sequential-construction**: Axis processing order (split intersections → weld endpoints → trace rooms) ensures accurate door positioning.  
- **dependency-fp08-r13**: Coordinate mapping relies on pre-split axes and wall network for reliable model alignment.  
- **dependency-fp08-r16**: Plan integration confirms that downstream steps (e.g., cutting openings) depend on resolved door positions.  

## Execution Checklist
1. **Inspect Inventory**:  
   - Use `inspect` to confirm `split_axes` and `wall_network` are available.  
   - Ensure no redundant calibrations (e.g., `calibrate_mosaic`) are needed.  

2. **Resolve Door Positions**:  
   - Execute `resolve_door_positions` to generate `door_positions`.  
   - This step requires `split_axes` and `wall_network` as inputs.  

3. **Publish Deliverable**:  
   - Use `inspect` again to verify `door_positions` is confirmed in `available_outputs`.  
   - Call `publish` only when all required artifacts (e.g., `door_positions`) are present.  

## Cautions
- **Input Dependency**: `split_axes` and `wall_network` must be preprocessed; skipping them voids this step.  
- **Single-Use Rule**: `resolve_door_positions` cannot be repeated once executed.  
- **No Redundant Actions**: Avoid recalibrating fragments (e.g., `calibrate_east_sheet`) if `assembled_plan` and `metric_mosaic` are already available.  

Current observations and environment feedback always override this skill.