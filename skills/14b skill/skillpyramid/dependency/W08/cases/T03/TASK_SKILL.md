# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` target when the workpiece starts with no prior processing, including necessary prerequisite steps.

## Possible Strategies
1. Execute `activate_joint` to produce `output:activate_joint` as a prerequisite for `shape_joint`.
2. Run `shape_joint` to produce the required `output:shape_joint`.
3. Verify output availability via `inspect` before submission.
4. Submit via `finish_work_order` once the target is confirmed.

## Retrieved Lessons
- **dependency-w08-r04**: Confirmed that `shape_joint` requires `output:activate_joint` as a prerequisite. If `activate_joint` is missing, it must be executed before `shape_joint`.
- **dependency-w08-r20**: Direct submission is valid once the required output is available, avoiding redundant processing.

## Execution Checklist
1. **Check for prerequisite**: Use `inspect` to confirm if `output:activate_joint` is available in `available_outputs`. If not, execute `activate_joint` to generate it.
2. **Run shape_joint**: Execute the `shape_joint` tool to produce `output:shape_joint`. This consumes 1 work unit.
3. **Verify output**: Use `inspect` to confirm `output:shape_joint` is in `available_outputs`. Ensure no errors or missing prerequisites are reported.
4. **Submit**: Use `finish_work_order` to submit the workpiece once `output:shape_joint` is confirmed.

## Cautions
- Repeating `activate_joint` or `shape_joint` after completion will scrap the workpiece.
- Ensure `output:activate_joint` is completed before `shape_joint` to avoid irreversible failure.
- Always verify output existence via `inspect` before submission to avoid invalid delivery.

Current observations and environment feedback always override this skill.