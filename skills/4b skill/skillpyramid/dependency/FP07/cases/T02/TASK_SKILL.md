# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using wall axes and room boundaries when they are available in the inventory

## Possible Strategies
1. Check if wall_axes and room_boundaries are available in the inventory
2. If room_boundaries are not available, trace rooms from wall_network to generate them
3. Call resolve_door_positions to produce door_positions
4. Confirm door_positions is in the inventory before publishing

## Retrieved Lessons
- resolve-door-positions (uses wall axes and room boundaries)
- floor-plan-model-construction (orchestrates model assembly)
- floor-plan-model-orchestration (coordinates model validation)

## Execution Checklist
1. **Verify wall_axes is available** (from extract_wall_axes)
2. **Check if room_boundaries is in inventory**:
   - If present, proceed to step 3
   - If not present, call `trace_rooms` to generate room_boundaries
3. **Call resolve_door_positions** to locate door openings in model coordinates
4. **Confirm door_positions is in available_outputs**
5. **Publish** when all required artifacts (door_positions) are confirmed in inventory

## Cautions
- Ensure wall_axes and room_boundaries are available before calling resolve_door_positions
- If room_boundaries are missing, trace_rooms must be called first using wall_network (from weld_endpoints)
- Processing is single-use; repeating steps voids the candidate
- Publication requires all artifacts (door_positions) to be in confirmed inventory
- Do not call resolve_door_positions without completed wall_axes and room_boundaries
- Resource constraints (work_units, calls) must be respected
- Starting_stock includes wall_network (from weld_endpoints) which is needed for tracing rooms

Current observations and environment feedback always override this skill.