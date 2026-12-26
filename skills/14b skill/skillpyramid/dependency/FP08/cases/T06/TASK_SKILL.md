# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates (`door_positions`) by processing the assembled plan and creating a wall network.

## Possible Strategies
1. Extract wall axes from the assembled plan.
2. Split intersections in the axes.
3. Weld endpoints to form a connected wall network.
4. Resolve door positions using the wall network.
5. Submit via `publish` when `door_positions` is confirmed.

## Retrieved Lessons
- **dependency-fp08-r07**: Requires wall network prerequisite for door position resolution.
- **dependency-fp08-r14**: Emphasizes ordered processing of wall network before door positioning.
- **dependency-fp08-r01**: Highlights coordinate resolution dependency on assembled plan and metric calibration.

## Execution Checklist
1. **Verify assembled_plan availability**  
   Confirm `assembled_plan` is in the starting_stock.

2. **Generate wall_network if missing**  
   - Use `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.  
   - Use `split_intersections` on `wall_axes` to produce `split_axes`.  
   - Use `weld_endpoints` on `split_axes` to produce `wall_network`.

3. **Resolve door positions**  
   Execute `resolve_door_positions` to generate `door_positions`.

4. **Confirm inventory completeness**  
   Ensure `door_positions` is in the confirmed inventory.

5. **Submit deliverable**  
   Use `publish` to end the work order.

## Cautions
- Wall network generation may require intermediate steps (axes extraction, intersection splitting).
- Avoid repeating processing steps already completed in starting_stock.
- Verify resource constraints before executing high-cost operations.
- `resolve_door_positions` must be executed after wall network generation.

Current observations and environment feedback always override this skill.