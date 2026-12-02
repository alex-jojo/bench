# Confirm and Submit Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate that Preview and Print components are already ready in the starting stock and submit the workstation without additional installations.

## Possible Strategies
- Inspect the current state to confirm `preview_ready` and `print_ready` are already available.
- Submit the installation immediately since both required outputs are pre-installed.

## Retrieved Lessons
- **dependency-cu05-cu05-r11**: Confirms that `preview_ready` is already in starting stock and does not require installation.
- **dependency-cu05-cu05-r19**: Validates that `print_ready` is pre-installed and no installations are needed.
- **sequential-component-installation-with-dependency-chains**: Reinforces that no installations are required as prerequisites are already met.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to verify `preview_ready` and `print_ready` are present in `available_outputs`.
2. **Confirm Readiness**: Ensure both outputs are explicitly listed in `starting_stock` and not voided by missing prerequisites.
3. **Submit Installation**: Call `submit_installation` only after confirming both `preview_ready` and `print_ready` are ready, as required.

## Cautions
- **No Installations**: Do not attempt to install `preview` or `print` components, as they are already ready in the starting stock.
- **Final Action**: Submission is irreversible and ends the work order. Ensure both required outputs are explicitly confirmed before proceeding.
- **Resource Management**: No work units are needed for submission, as it is triggered by the presence of required outputs.

Current observations and environment feedback always override this skill.