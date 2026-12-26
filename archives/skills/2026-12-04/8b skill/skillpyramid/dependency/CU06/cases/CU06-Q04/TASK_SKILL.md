# Print Installation Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) on the workstation while validating prerequisites to avoid image voidance, ensuring all required outputs are available before submission.

## Possible Strategies
1. Validate prerequisites for `print_ready` using dependency checks
2. Install `print_ready` if not already available
3. Submit the installation when all required outputs are confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Use `inspect` to confirm `layout_ready` (already in starting_stock) and other dependencies before installing `print_ready` (from `prerequisite-validation-installation`)
- **Sequential Installation**: Follow the validated order from `dependency-cu06-cu06-r13` for Print component installation
- **Resource Management**: Track work units (11 available) and remaining calls (13) for installation steps

## Execution Checklist
- **Initial Inspection**: Use `inspect` to confirm `print_ready` is not in `available_outputs` and verify `layout_ready` (and other dependencies) are present
- **Install Print**: Execute `install_print` to produce `print_ready` (consumes 1 work unit)
- **Final Submission**: Use `submit_installation` when `print_ready` is confirmed in `available_outputs` (consumes 1 call)

## Cautions
- Installing `print_ready` with missing prerequisites (e.g., `layout_ready`) voids the image
- Ensure all dependencies are validated before installation
- Track remaining work units (11 available) and calls (13 remaining) to avoid resource exhaustion

Current observations and environment feedback always override this skill.