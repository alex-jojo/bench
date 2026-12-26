# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs for the workstation.

## Possible Strategies
Install the Export and Print components in any order, as they have no dependencies. Submit the workstation once both components are ready.

## Retrieved Lessons
- Use the `install_export` and `install_print` tools directly, as no dependencies exist in the starting stock.
- Follow the sequence of installations to ensure both components are ready before submission.

## Execution Checklist
1. **Inspect** the current state to confirm no components are already ready (starting stock is empty).
2. **Install Export** using the `install_export` tool to produce `export_ready`.
3. **Install Print** using the `install_print` tool to produce `print_ready`.
4. **Submit** the workstation using the `submit_installation` tool once both `export_ready` and `print_ready` are confirmed.

## Cautions
- Ensure no prerequisites are missing (none in starting stock).
- Avoid installing redundant components beyond the required ones.
- Submit only when both `export_ready` and `print_ready` are present in available_outputs.
- Do not attempt to install components that are already ready or with missing prerequisites, as it will void the image.