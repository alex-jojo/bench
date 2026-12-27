# install_export_preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the required outputs, leveraging existing pre-installed components and minimizing calls.

## Possible Strategies
1. **Inspect** the current state to confirm Export and Preview are not already ready.
2. **Install** the missing components in sequence if required.
3. **Submit** the work order once both required outputs are confirmed.

## Retrieved Lessons
- **dependency-cu01-cu01-r01**: Use sequential installation for component dependencies, though only Export and Preview are needed here.
- **dependency-cu01-cu01-r16**: Manage resources carefully to avoid work unit exhaustion.
- **dependency-cu01-cu01-r07**: Adhere to single-use installation rules to prevent image voiding.

## Execution Checklist
1. **Inspect** the available_outputs to verify `export_ready` and `preview_ready` are not already present.
2. **Install** the `install_export` tool to produce `export_ready`.
3. **Install** the `install_preview` tool to produce `preview_ready`.
4. **Submit** the work order using `submit_installation` when both outputs are confirmed.

## Cautions
- Avoid installing components that are already ready to prevent voiding the image.
- Ensure sufficient work units are available for installations.
- Submit only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.
- Do not attempt to install components outside the required outputs unless explicitly needed.