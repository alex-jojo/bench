# Install Print and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) and submit the installation to fulfill the target output.

## Possible Strategies
1. Verify `print_ready` is not already installed.
2. Install `print_ready` using `install_print`.
3. Submit the completed installation via `submit_installation`.

## Retrieved Lessons
- **install-runtime**: `runtime_ready` is a prerequisite for `print_ready`, but it is already present in `starting_stock`.
- **dependency-cu11-cu11-r13**: `print_ready` requires `runtime_ready` to be installed first, which is confirmed in `starting_stock`.

## Execution Checklist
1. **Inspect** `available_outputs` to confirm `print_ready` is missing:
   - If `print_ready` is present, skip installation.
   - If `print_ready` is missing, proceed to install.
2. **Install Print**:
   - Use `install_print` to install the locked Print component.
   - Ensure `print_ready` is added to `available_outputs` via inspection.
3. **Submit Installation**:
   - Use `submit_installation` to finalize the work order once `print_ready` is confirmed.

## Cautions
- **Runtime Prerequisite**: `runtime_ready` is already in `starting_stock`, so no additional action is needed.
- **Single-Use Constraint**: Installing `print_ready` when it is already present or with missing prerequisites voids the image.
- **Submission Only When Ready**: Submit only after `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.