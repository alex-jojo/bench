# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates for a floor-plan deliverable using pre-existing wall network data.

## Possible Strategies
Leverage the pre-validated wall_network in starting_stock to directly resolve door positions without recalibrating fragments or reprocessing room boundaries.

## Retrieved Lessons
- **dependency-fp12-r07**: Confirm wall_network is fully constructed before resolving positions. Resolve_door_positions requires wall_network (from weld_endpoints) and room_boundaries (from trace_rooms), but room_boundaries may be optional if wall_network contains sufficient spatial context.
- **dependency-fp12-r13**: Resolve_door_positions is a direct prerequisite for cut_openings, but this task only requires door_positions, not walls_with_openings.
- **dependency-fp12-r18**: Wall_network in starting_stock may bypass earlier steps like build_wall_footprints, but resolve_door_positions must still be explicitly executed.

## Execution Checklist
1. **Verify wall_network availability**: Confirm wall_network is in starting_stock (already present).
2. **Execute resolve_door_positions**: Use the wall_network to locate scheduled openings in model coordinates.
3. **Confirm door_positions**: Check available_outputs to ensure door_positions is generated.
4. **Publish**: Only call publish when door_positions is confirmed in inventory.

## Cautions
- Ensure wall_network is fully constructed before resolving positions (no partial or failed weld_endpoints).
- Avoid redundant processing of already completed operations (e.g., do not re-execute stitch_sheets or trace_rooms).
- If room_boundaries are required for door positioning (per dependency-fp12-r07), this workflow may fail. Monitor inventory for door_positions after resolve_door_positions to validate correctness.

Current observations and environment feedback always override this skill.