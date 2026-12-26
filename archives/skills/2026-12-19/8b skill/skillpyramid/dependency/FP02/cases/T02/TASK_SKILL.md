# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing plan components to fulfill floor-plan deliverables

## Possible Strategies
1. Verify availability of required plan components (assembled_plan, split_axes, metric_mosaic)
2. Execute door position resolution using resolve_door_positions tool
3. Validate completion of door_positions output
4. Submit deliverable using publish tool when all requirements are met

## Retrieved Lessons
- **dependency-fp02-r10**: Door position resolution requires split_axes as input and is a prerequisite for walls_with_openings
- **create-walls-with-openings**: Door positions must be resolved before cutting openings in walls
- **dependency-fp02-r09**: Resolve door positions before cut_openings to provide necessary coordinates

## Execution Checklist
1. **Confirm prerequisites**: 
   - Check available_outputs contains split_axes (from starting stock)
   - Verify metric_mosaic and assembled_plan are present for calibration
2. **Execute resolution**: 
   - Use `resolve_door_positions` tool with available plan components
   - This produces the required `door_positions` output
3. **Validate output**: 
   - Inspect to confirm `door_positions` is in available_outputs
   - Ensure no processing errors occurred
4. **Submit deliverable**: 
   - Use `publish` tool when all required outputs (specifically door_positions) are confirmed

## Cautions
- Do not execute resolve_door_positions if split_axes is missing (already in starting stock)
- Avoid redundant processing of completed operations
- Ensure all prerequisite plan components are available before initiating resolution
- Submission requires explicit call to publish tool with confirmed door_positions

Current observations and environment feedback always override this skill.