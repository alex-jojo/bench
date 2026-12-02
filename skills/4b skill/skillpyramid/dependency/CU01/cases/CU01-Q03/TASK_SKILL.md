# Install Print for Workstation Usage

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve print_ready for workstation delivery, leveraging existing resources and installation rules.

## Possible Strategies
1. Inspect current outputs and resources to verify if print_ready is already available.
2. Install the Print component using the install_print tool if it is not already ready.
3. Submit the installation once print_ready is confirmed.

## Retrieved Lessons
- **Prerequisite Delegation**: Use core installation sequences for dependent components (e.g., runtime, glyph) when needed.
- **Single-Use Installation**: Ensure no duplicate installations and verify work units before installation.

## Execution Checklist
1. **Inspect**: Confirm available_outputs and remaining resources using the `inspect` tool.
2. **Install Print**: If `print_ready` is not in available_outputs, execute `install_print`.
3. **Submit**: Once `print_ready` is confirmed, use `submit_installation` to finalize the work order.

## Cautions
- Avoid installing components already ready to prevent voiding the image.
- Verify that no prerequisites are missing before installing Print.
- Ensure sufficient work units and release candidates are available for installation.
- Submit only when all requested outputs (print_ready) are confirmed as ready.

Current observations and environment feedback always override this skill.