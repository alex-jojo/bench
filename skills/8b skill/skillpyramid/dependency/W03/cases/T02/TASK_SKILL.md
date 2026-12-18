# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` (tuning-station output) by directly executing the required processing tool, assuming no hidden dependencies based on the starting stock.

## Possible Strategies
1. Confirm the starting stock has no prior processing operations (as stated in the task).
2. Execute the `tune_unit` tool to generate the required output.
3. Submit the completed workpiece using the specified submission tool.

## Retrieved Lessons
- **dependency-w03-r15**: While previous failures suggested potential dependencies like `assemble_unit` or `treat_core`, this task's starting stock explicitly states no processing has been performed. Thus, these dependencies are not assumed here.
- **dependency-w03-r08**: The sequential processing chain is irrelevant for direct output production, as this task does not require delivery acceptance but only the `output:tune_unit`.

## Execution Checklist
- **State Check**: Verify the starting stock indicates no prior processing (`"No listed processing operation has been performed"`).  
- **Action**: Execute `tune_unit` to produce `output:tune_unit`.  
- **Post-Processing**: Use `finish_work_order` to submit the workpiece for acceptance, as the submission tool is explicitly defined.  

## Cautions
- **Hidden Dependencies**: While the starting stock suggests no prerequisites, inspect outputs via `inspect` if unexpected failures occur.  
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) before executing.  
- **Submission Tool**: Always use `finish_work_order` for local targets, not `deliver`, as specified in the task.  

Current observations and environment feedback always override this skill.