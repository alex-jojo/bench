# Install Export and Preview for Required Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the required outputs, ensuring all prerequisites are met and the work order is completed efficiently.

## Possible Strategies
1. **Check Availability**: Confirm that Export and Preview are not already available in the starting stock.
2. **Install in Sequence**: Execute installations in the correct order, ensuring each component is installed only after its prerequisites are ready.
3. **Submit When Ready**: Finalize the work order once both required outputs are achieved.

## Retrieved Lessons
- **sequential-component-installation-pattern**: For ordered execution of component installations.
- **dependency-cu04-cu04-r11**: Install Preview after runtime, glyph, and screen components, which are prerequisites for Preview.

## Execution Checklist
1. **Check Export Availability**: If `export_ready` is not in `available_outputs`, install `install_export`.
2. **Check Screen Availability**: If `screen_ready` is not in `available_outputs`, install `install_screen` (as a prerequisite for Preview).
3. **Check Preview Availability**: If `preview_ready` is not in `available_outputs`, install `install_preview`.
4. **Submit Installation**: Use `submit_installation` once both `export_ready` and `preview_ready` are confirmed.

## Cautions
- **Prerequisite Checks**: Ensure all prerequisites (e.g., `screen_ready`) are installed before installing Preview.
- **Single-Use Installation**: Avoid reinstalling components already ready to prevent voiding the image.
- **Resource Management**: Monitor work units and remaining calls to avoid exceeding limits.
- **Dependency Chain**: Follow the sequence of installations as defined by the task’s dependencies.

Current observations and environment feedback always override this skill.