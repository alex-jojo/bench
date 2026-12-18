# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` deliverable by sequentially activating and shaping the joint, assuming no prior processing in starting_stock.

## Possible Strategies
1. **Activate the Joint**: Use `activate_joint` to produce the required `output:activate_joint` (prerequisite for shaping)
2. **Shape the Joint**: Execute `shape_joint` with the activated joint as input to produce `output:shape_joint`
3. **Submit**: Use `finish_work_order` to submit the completed shaped joint output

## Retrieved Lessons
- **dependency-w07-r04**: Direct shaping requires activated joint input
- **dependency-w07-r03**: Activation is prerequisite for joint processing
- **product-delivery-workflow**: Submission via `finish_work_order` for local orders

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing (as per task instruction)
2. **Activate Joint**: 
   - Execute `activate_joint` 
   - Verify `output:activate_joint` appears in `available_outputs`
3. **Shape Joint**: 
   - Execute `shape_joint` using the activated joint output 
   - Confirm `output:shape_joint` is available via `inspect`
4. **Submit**: 
   - Use `finish_work_order` when `output:shape_joint` is confirmed available
   - Ensure all required outputs are present before submission

## Cautions
- **Prerequisite Dependency**: Requires `activate_joint` before `shape_joint` due to tool dependencies
- **No Parallel Processing**: Must follow activation → shaping sequence to avoid failed operations
- **Resource Management**: Ensure sufficient work units (minimum 24) for both steps
- **Submission Tool**: Use `finish_work_order` for local orders, not `deliver`

Current observations and environment feedback always override this skill.