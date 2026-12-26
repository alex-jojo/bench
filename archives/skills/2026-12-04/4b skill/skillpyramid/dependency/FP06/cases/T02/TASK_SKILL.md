# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using existing wall axes, split axes, and assembled plan data.

## Possible Strategies
1. Verify that wall axes and split axes are already processed (from starting stock).  
2. Use `resolve_door_positions` to map scheduled openings to model coordinates.  
3. Confirm the output `door_positions` is in the inventory before publishing.  

## Retrieved Lessons
- **resolve_door_positions**: Directly produces the required output `door_positions`.  
- **complete-model-construction**: Requires spatial alignment of wall axes and split axes for accurate door positioning.  

## Execution Checklist
1. **Inspect** the available outputs to confirm `wall_axes` and `split_axes` are present (from starting stock).  
2. **Resolve door positions** by executing `resolve_door_positions` (produces `door_positions`).  
3. **Check** if `door_positions` is confirmed in the inventory.  
4. **Publish** the deliverable using `publish` when all required artifacts are validated.  

## Cautions
- Ensure `wall_axes` and `split_axes` are already processed; avoid redundant calibrations.  
- Do not repeat `resolve_door_positions` if `door_positions` is already confirmed.  
- If `door_positions` is missing, verify that `wall_axes` and `split_axes` are correctly aligned.  

Current observations and environment feedback always override this skill.