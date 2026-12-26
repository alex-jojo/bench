# Activate Joint with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-processing: Generate output:activate_joint by validating prerequisites and executing the joint-activation station.

## Possible Strategies
Validate that required prerequisites (treated core and calibrated fixture) are available in starting_stock, then execute the activate_joint tool to produce the target output. Reuse shared prerequisite validation logic to avoid irreversible workpiece scrapping.

## Retrieved Lessons
- **prerequisite-validation-for-processing-steps**: Verify required outputs/dependencies are available before executing any processing step
- **dependency-w03-r03**: Direct Activation for Target Output with Prerequisite Validation via Shared Step (confirmed that activate_joint alone suffices when prerequisites are met)

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains "treated core output" and "calibrated fixture output" as stated in the task
2. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing activate_joint | provides: validation confirmation]
3. Execute `activate_joint` to produce output:activate_joint (consumes 1 work unit)
4. Use `inspect` to verify output:activate_joint is available in available_outputs
5. Submit result via `finish_work_order` when output:activate_joint is confirmed

## Cautions
- Ensure no prior processing steps have consumed the treated core or calibrated fixture outputs (already present in starting_stock per task instruction)
- Verify activate_joint has no additional hidden prerequisites beyond what's explicitly stated in starting_stock
- Processing steps are single-use; repeating activate_joint permanently scraps the workpiece
- Always validate prerequisites before executing any processing step to avoid irreversible failures

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: prerequisite-validation-for-processing-steps | when: the workflow needs prerequisite-validation-for-processing-steps | provides: Verify required outputs/dependencies are available before executing any processing step]