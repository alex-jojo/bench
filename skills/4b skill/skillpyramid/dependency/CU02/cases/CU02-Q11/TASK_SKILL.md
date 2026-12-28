# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready` with minimal calls.

## Possible Strategies
1. **Inspect current state** to confirm `preview_ready` and `print_ready` are not already available.
2. **Install missing components** in sequence, ensuring no prerequisites are missing.
3. **Submit** once both components are ready.

## Retrieved Lessons
- **Component Installation with Dependency Chains**: Install components in sequence, ensuring prerequisites are met.
- **Single-Use Installation**: Avoid installing components already ready or with missing prerequisites.

## Execution Checklist
1. **Inspect** the current available outputs to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the work order via `submit_installation` once both outputs are confirmed ready.

## Cautions
- **Dependency Check**: Ensure no prerequisites are missing for `install_preview` or `install_print` (none are listed in tools).
- **Work Units**: Verify sufficient work units remain after installations (11 available, 2 used for installations).
- **Submission**: Only submit when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.