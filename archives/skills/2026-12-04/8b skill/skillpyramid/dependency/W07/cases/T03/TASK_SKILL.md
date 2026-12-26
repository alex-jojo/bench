# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` directly when no prior processing is required, leveraging the joint-shaping station's standalone capability.

## Possible Strategies
1. Confirm starting_stock indicates no prior processing via `inspect`.
2. Execute `shape_joint` tool directly as it produces the required output without documented prerequisites.
3. Validate completion via `inspect` and submit using `finish_work_order`.

## Retrieved Lessons
- **dependency-w07-r04**: Direct execution of `shape_joint` is valid when activated joint is available, but this task assumes no prior steps.
- **dependency-w07-r03**: Confirms prerequisite validation via `inspect` is critical before execution.
- **dependency-w07-r19**: Emphasizes single-use processing and explicit prerequisite checks, which apply here.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `starting_stock` shows no prior processing via `inspect`.  
2. **Execute Tool**: Run `shape_joint` to produce `output:shape_joint`.  
3. **Inspect Outputs**: Use `inspect` to confirm `output:shape_joint` appears in `available_outputs`.  
4. **Submit**: If target is met, use `finish_work_order` to submit.

## Cautions
- Assumes no hidden prerequisites; verify `starting_stock` state explicitly.  
- Avoid repeating `shape_joint` after completion, as it scraps the workpiece.  
- Ensure `inspect` confirms prerequisites before execution.  
Current observations and environment feedback always override this skill.