# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly when no prior processing is listed in starting_stock, ensuring all prerequisites are met.

## Possible Strategies
1. **Activate Joint First**: Since `shape_joint` requires `output:activate_joint` as input (implied by dependency-w08-r04), run `activate_joint` to generate it.
2. **Shape Joint**: Use `shape_joint` to produce the target output after ensuring `output:activate_joint` is available.
3. **Submit**: Use `finish_work_order` to submit the completed output once all steps are verified.

## Retrieved Lessons
- **dependency-w08-r04**: Direct shaping from activated joint (requires `output:activate_joint` as input).
- **dependency-w08-r02**: Direct tool activation for target output if prerequisites are met.
- **dependency-w08-r03**: `activate_joint` is a standalone tool for generating `output:activate_joint` without prerequisites.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing (as stated in `starting_stock`).
2. **Run `activate_joint`**:
   - Action: `activate_joint`
   - Input: None (starting_stock has no prior processing)
   - Output: `output:activate_joint`
3. **Run `shape_joint`**:
   - Action: `shape_joint`
   - Input: `output:activate_joint` (produced in step 2)
   - Output: `output:shape_joint`
4. **Inspect**:
   - Action: `inspect`
   - Verify `output:shape_joint` is available and operations are recorded.
5. **Submit**:
   - Action: `finish_work_order`
   - Confirm submission using the correct tool for local orders.

## Cautions
- **Prerequisite Dependency**: `shape_joint` requires `output:activate_joint`, which must be generated first. Skipping this step will fail.
- **No Redundant Steps**: Avoid repeating `activate_joint` or omitting `inspect`, as this scrapes the workpiece.
- **Tool Specificity**: Use `finish_work_order` for local orders; `deliver` is for delivery orders requiring additional steps (not needed here).
- **Resource Management**: Ensure sufficient work units (24 available; 2 used for activation and shaping, leaving 22).

Current observations and environment feedback always override this skill.