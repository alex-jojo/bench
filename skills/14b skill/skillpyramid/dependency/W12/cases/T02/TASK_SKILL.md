# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` tuning-station output when the activated joint is already present in the starting stock, avoiding redundant operations.

## Possible Strategies
Directly execute the `tune_unit` processing step to produce the required output, leveraging the pre-existing `output:activate_joint` and avoiding unnecessary steps.

## Retrieved Lessons
- **dependency-w12-r15** confirms that `tune_unit` execution can proceed after validating core/joint prerequisites, but this task already has the activated joint available.
- **dependency-w12-r10** highlights that pre-existing `output:activate_joint` should be reused without regeneration, aligning with this task's starting stock.

## Execution Checklist
1. Use `inspect` to confirm `output:tune_unit` is not already present in available_outputs
2. Execute `tune_unit` to produce the required output (consumes 1 work unit)
3. Use `finish_work_order` to submit the completed output and end the work order

## Cautions
- Do not assume hidden prerequisites for `tune_unit` - its tool description specifies no inputs are required
- Verify work units are sufficient (minimum 1) before executing `tune_unit`
- Do not regenerate `output:activate_joint` as it is already present in starting stock

Current observations and environment feedback always override this skill.