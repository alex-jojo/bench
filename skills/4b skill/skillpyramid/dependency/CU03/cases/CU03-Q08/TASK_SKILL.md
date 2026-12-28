# Install Export and Print for Required Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` when they are not already available in the starting stock.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` and `print_ready` are not already available.
2. **Install the Export component** using `install_export` to produce `export_ready`.
3. **Install the Print component** using `install_print` to produce `print_ready`.
4. **Submit the installation** once both components are confirmed as ready.

## Retrieved Lessons
- **dependency-cu03-cu03-r09**: Validate component dependencies to ensure installations proceed without voiding the image.
- **dependency-cu03-cu03-r14**: Avoid installing non-required components without prerequisites to prevent irreversible failures.
- **dependency-cu03-cu03-r19**: Follow a validated installation sequence for required outputs.

## Execution Checklist
1. **Inspect** the current state to verify `export_ready` and `print_ready` are not already available.
2. **Install Export** using `install_export`:
   - Confirm no prerequisites are missing (none specified in this task).
   - Ensure the installation is valid and `export_ready` is added to `available_outputs`.
3. **Install Print** using `install_print`:
   - Confirm no prerequisites are missing (none specified in this task).
   - Ensure the installation is valid and `print_ready` is added to `available_outputs`.
4. **Submit** the installation using `submit_installation` once both components are ready.

## Cautions
- **Do not install unnecessary components** (e.g., `install_pdf`, `install_preview`) unless explicitly required.
- **Verify prerequisites** for each installation to avoid voiding the image.
- **Submit only when both required outputs are confirmed** to ensure task completion.
- **Monitor work units** to avoid exceeding the available limit (11 work units).