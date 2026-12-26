# Install Preview and Print for Export Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where Export is already ready, ensuring all required outputs (export_ready, preview_ready, print_ready) are fulfilled.

## Possible Strategies
1. Verify that Preview and Print are not already installed.
2. Install Preview using the `install_preview` tool.
3. Install Print using the `install_print` tool.
4. Submit the installation once both components are ready.

## Retrieved Lessons
- **Starting Stock Verification**: Confirm that `export_ready` is already present (as per starting_stock) and no other installations are required for this task.
- **Prerequisite Management**: Ensure that `layout_ready` (required for Preview) is already available in the starting_stock.
- **Work Unit Conservation**: Use work_units efficiently, as each installation consumes one unit.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm that `preview_ready` and `print_ready` are not already installed.
2. **Install Preview**: If `preview_ready` is not present, execute `install_preview` to produce `preview_ready`.
3. **Install Print**: If `print_ready` is not present, execute `install_print` to produce `print_ready`.
4. **Submit Installation**: Once both `preview_ready` and `print_ready` are confirmed as ready, use `submit_installation` to finalize the work order.

## Cautions
- Avoid installing components that are already ready, as this voids the image.
- Ensure that work_units are sufficient for the required installations.
- Do not reorder installations if prerequisites are missing, as this may lead to irreversible failures.
- Always verify the availability of prerequisites (e.g., `layout_ready` for Preview) before installation.