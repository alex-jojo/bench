# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by first completing core treatment and then shaping the joint.

## Possible Strategies
1. Ensure core treatment is completed using the `treat_core` tool.
2. Execute the `shape_joint` tool to generate the required output.
3. Verify the output is available and submit the work order.

## Retrieved Lessons
- **dependency-w05-r04**: Direct joint shaping requires core treatment as a prerequisite. This skill integrates the `treat-core-formation` skill to ensure `output:treat_core` is available before shaping the joint.
- **dependency-w05-r08**: Sequential processing for product delivery includes core treatment as a foundational step, aligning with the need to generate `output:treat_core` first.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing has been performed (as per task instruction).
2. **Run Core Treatment**: Execute `treat_core` to produce `output:treat_core`.
3. **Inspect Core Treatment**: Use `inspect` to confirm `output:treat_core` is available.
4. **Shape the Joint**: Execute `shape_joint` to generate `output:shape_joint`.
5. **Verify Output**: Perform `inspect` to confirm `output:shape_joint` is added to `available_outputs`.
6. **Submit Work Order**: Use `finish_work_order` to submit the completed `output:shape_joint`.

## Cautions
- **Prerequisite Dependency**: Assumes `output:treat_core` is required for `shape_joint`. If this is not the case, the workflow may fail. Verify the acceptance rules for `output:shape_joint`.
- **Work Units**: Consumes 2 work units for `treat_core` and 1 for `shape_joint`, totaling 3. Ensure sufficient work units (24 available).
- **No Repeats**: Repeating any step will scrap the workpiece. Proceed with care.
- **Submission Tool**: Use `finish_work_order` to submit the final output, as per the task's submission tool specification.

Current observations and environment feedback always override this skill.