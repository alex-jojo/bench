# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` by executing the joint-activation station when the required inputs (treated core and calibrated fixture) are available in the starting stock.

## Possible Strategies
1. **Direct Execution**: Since the treated core and calibrated fixture are pre-supplied, directly trigger the `activate_joint` tool to produce the required output.
2. **Validation Check**: Use `inspect` to confirm the availability of intermediate outputs before proceeding.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure all required inputs (treated core, calibrated fixture) are present in starting stock before initiating processing.
- **Sequential Processing**: Follow the tool's defined workflow to avoid redundant or invalid steps.

## Execution Checklist
1. **Confirm Inputs**: Verify that `treat_core` and `calibrate_bench` are available in the starting stock.
2. **Execute Tool**: Run `activate_joint` to generate `output:activate_joint`.
3. **Inspect Results**: Use `inspect` to confirm the output is available and valid.
4. **Submit Output**: Use `finish_work_order` to submit the completed product.

## Cautions
- **Input Availability**: Ensure no missing prerequisites before executing `activate_joint`.
- **No Redundancy**: Avoid reusing completed operations or skipping steps that are required by the task rules.
- **Resource Management**: Monitor work units and remaining calls to avoid over-consumption.

Current observations and environment feedback always override this skill.