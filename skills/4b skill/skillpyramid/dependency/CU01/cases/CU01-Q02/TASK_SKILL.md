# Install Export for Requirement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required `export_ready` output, leveraging existing starting stock components.

## Possible Strategies
1. **Direct Installation**: Since `export_ready` is not in the starting stock, install the `install_export` tool directly. No additional prerequisites are required beyond the starting stock components (font_ready, glyph_ready, runtime_ready, text_ready).
2. **Sequence Verification**: Confirm that no prerequisite components are missing for `export_ready` (none are specified beyond the starting stock).

## Retrieved Lessons
- **dependency-cu01-cu01-r01**: Use a standardized installation sequence for `export_ready`, but since only `export_ready` is required and no additional dependencies are specified, direct installation is sufficient.
- **dependency-cu01-cu01-r19**: Leverage shared installation sequences for text_ready, but this task only requires `export_ready`.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `export_ready` is not in the available_outputs (as per starting_stock).
2. **Install Export**: Use the `install_export` tool to install the Export component.
3. **Submit**: Once `export_ready` is confirmed in available_outputs, submit the installation.

## Cautions
- **Single-Use Installation**: Installing `export_ready` directly is safe since no missing prerequisites are identified. Reinstalling voids the image.
- **Resource Constraints**: Ensure work units are available (11 remaining) and no other components are required beyond the starting stock.
- **Submission**: Submit only when `export_ready` is confirmed in available_outputs.

Current observations and environment feedback always override this skill.