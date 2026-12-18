# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls from the network, resolving door positions using the assembled plan, and cutting openings in wall solids.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` on the existing `wall_network` to generate `wall_solids`.
2. **Resolve Door Positions**: Leverage `resolve_door_positions` with `assembled_plan` and `wall_network` to determine opening locations.
3. **Cut Openings**: Apply `cut_openings` to `wall_solids` using resolved door positions to produce `walls_with_openings`.

## Retrieved Lessons
- **dependency-fp11-r16**: Confirms `extrude_walls → resolve_door_positions → cut_openings` as a validated sequence for generating `walls_with_openings`.
- **dependency-fp11-r06**: Emphasizes the necessity of `assembled_plan` and `wall_network` for accurate door position resolution.
- **sequential-model-assembly**: Reinforces strict sequential execution to avoid missing prerequisites (e.g., wall solids must exist before openings are cut).

## Execution Checklist
1. **Extrude Walls**  
   - **Action**: `extrude_walls`  
   - **Inputs**: `wall_network` (from starting stock)  
   - **Output**: `wall_solids` (required for subsequent steps)  
   - **Check**: Confirm `wall_solids` is in `available_outputs` before proceeding.

2. **Resolve Door Positions**  
   - **Action**: `resolve_door_positions`  
   - **Inputs**: `assembled_plan` (from starting stock), `wall_network` (from starting stock)  
   - **Output**: `door_positions` (required for cutting openings)  
   - **Check**: Ensure `door_positions` is generated before proceeding to the next step.

3. **Cut Openings**  
   - **Action**: `cut_openings`  
   - **Inputs**: `wall_solids` (from `extrude_walls`), `door_positions` (from previous step)  
   - **Output**: `walls_with_openings` (target deliverable)  
   - **Check**: Verify `walls_with_openings` is in `available_outputs` to satisfy the task requirement.

4. **Publish**  
   - **Action**: `publish`  
   - **Condition**: Only execute if `walls_with_openings` is confirmed in `available_outputs` and all resources (work units, calls) are sufficient.  
   - **Check**: Ensure no missing inputs or prior failures in the sequence.

## Cautions
- **Strict Order**: Reordering steps (e.g., cutting openings before resolving door positions) will void the workflow due to missing inputs.  
- **Starting Stock**: Requires `wall_network` and `assembled_plan` in the initial inventory; these are provided in the task context.  
- **Resource Limits**: Monitor remaining work units and calls to avoid exceeding limits during processing.  
- **Irreversible Steps**: Once a processing tool is used, it cannot be repeated. Ensure all prerequisites are met before execution.  

Current observations and environment feedback always override this skill.