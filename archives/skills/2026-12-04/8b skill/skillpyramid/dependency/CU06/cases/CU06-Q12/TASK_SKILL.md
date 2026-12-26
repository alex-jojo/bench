# Preview and Print Installation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation after confirming Preview and Print components are ready, leveraging pre-installed starting_stock components.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are in `available_outputs` via inspection
2. Confirm no missing prerequisites exist for required outputs
3. Submit the installation when all requirements are met

## Retrieved Lessons
- **Prerequisite Validation**: Use inspection to confirm dependencies (from `prerequisite-validation-installation`)
- **Redundant Installation Avoidance**: Do not reinstall components already in `starting_stock` (from `dependency-cu06-cu06-r17`)
- **Direct Submission**: Submit immediately when required outputs are confirmed (from `dependency-cu06-cu06-r06`)

## Execution Checklist
- **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`
- **Verify Prerequisites**: Ensure no missing dependencies for required outputs (none needed due to starting_stock)
- **Submit Installation**: Execute `submit_installation` when both required outputs are confirmed available

## Cautions
- Assumes `preview_ready` and `print_ready` are already in `starting_stock` (as per task_instruction)
- Avoids redundant installation of pre-existing components
- Requires inspection to confirm state before submission
- No work units are consumed during inspection or submission

Current observations and environment feedback always override this skill.