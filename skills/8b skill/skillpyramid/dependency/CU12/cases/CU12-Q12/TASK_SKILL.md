# Preview and Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that `preview_ready` and `print_ready` are explicitly available in `available_outputs` and submit the workstation when requirements are met.

## Possible Strategies
1. Confirm `preview_ready` and `print_ready` are in `available_outputs` using `inspect`.
2. Submit the installation only if both required outputs are confirmed.

## Retrieved Lessons
- **component-installation-dependency-verification**: Validate prerequisites before installation, but skip installation if components are already present.
- **dependency-cu12-cu12-r13**: `print_ready` is directly produced by `install_print`, but submission succeeds when it is already in `available_outputs`.
- **dependency-cu12-cu12-r11**: `preview_ready` may have hidden dependencies, but the starting stock explicitly includes it, so no additional installation is needed.

## Execution Checklist
- **Confirm Availability**: Use `inspect` to verify `preview_ready` and `print_ready` are in `available_outputs`.  
- **Submit Installation**: Call `submit_installation` only when both required outputs are explicitly listed in `available_outputs`.

## Cautions
- **Avoid Redundant Installation**: Do not call `install_preview` or `install_print` if the outputs are already in `available_outputs` (would void the image).  
- **Work Unit Optimization**: Use `inspect` (zero work units) and `submit_installation` (zero work units) to minimize calls.  
- **Dependency Assumption**: The starting stock explicitly includes `preview_ready` and `print_ready`, so no further installation is required.  

Current observations and environment feedback always override this skill.