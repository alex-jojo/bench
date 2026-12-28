# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, ensuring all prerequisites are met and the workstation is ready for use.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already installed and which are missing.
2. **Install Missing Components**: Install Preview and Print in sequence, ensuring no prerequisites are missing.
3. **Submit Installation**: Once all required outputs are ready, submit the workstation for final verification.

## Retrieved Lessons
- **dependency-cu12-cu12-r01**: Confirm that starting stock includes pre-installed components (Font, Glyph, Layout, PDF, Runtime) and install required components in the correct order.
- **dependency-cu12-cu12-r17**: Install components sequentially to avoid missing prerequisites and ensure success.
- **dependency-cu12-cu12-r02**: Handle supplier-locked components by verifying prerequisites before installation.

## Execution Checklist
1. **Inspect** the current state to confirm that `preview_ready` and `print_ready` are not already available.
2. **Install Preview** using `install_preview` to produce `preview_ready`.
3. **Install Print** using `install_print` to produce `print_ready`.
4. **Submit** the installation using `submit_installation` once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

## Cautions
- **Do not install already ready components** (e.g., `export_ready` is already present, so no action is needed).
- **Ensure sufficient work units** are available for installations (start with 11 work units, use 2 for `install_preview` and `install_print`).
- **Validate prerequisites** before installing any component to avoid voiding the image.
- **Submit only when all required outputs are ready** to complete the work order successfully.

Current observations and environment feedback always override this skill.