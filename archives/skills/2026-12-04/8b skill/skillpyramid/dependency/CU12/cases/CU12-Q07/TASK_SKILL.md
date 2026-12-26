# Export and Print Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to achieve `export_ready` and `print_ready` outputs, then submit the workstation for final validation.

## Possible Strategies
1. Install required components in any order since no dependencies exist
2. Validate component readiness after each installation
3. Submit only when both required outputs are explicitly available

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm component readiness before installation (from `component-installation-dependency-verification`)
- **Failure Prevention**: Avoid installing already-ready components to prevent irreversible failures (from `install-component-with-dependency-verification`)
- **Targeted Installation**: Focus only on required outputs (`export_ready` and `print_ready`) per task instructions (from `dependency-cu12-cu12-r06`)

## Execution Checklist
- **Install Export**: Execute `install_export` to produce `export_ready` (costs 1 work unit)
- **Install Print**: Execute `install_print` to produce `print_ready` (costs 1 work unit)
- **Verify Availability**: Use `inspect` to confirm both `export_ready` and `print_ready` are in `available_outputs`
- **Submit Installation**: Call `submit_installation` only when both required outputs are explicitly present

## Cautions
- **Work Unit Limit**: Ensure at least 1 work unit remains before submission (initial 11 units - 2 used for installations = 9 remaining)
- **Irreversible Failure**: Installing already-ready components or missing prerequisites voids the image
- **Submission Condition**: Submit only when both `export_ready` and `print_ready` are explicitly listed in `available_outputs`

Current observations and environment feedback always override this skill.