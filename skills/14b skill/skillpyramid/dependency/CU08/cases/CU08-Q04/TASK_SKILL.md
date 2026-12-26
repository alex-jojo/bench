# Print Component Installation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component on a workstation when font, glyph, layout, raster, runtime, and text components are already present in the starting_stock, ensuring minimal calls and successful submission.

## Possible Strategies
Follow the hierarchical dependency workflow by first verifying that all prerequisites are already present in the starting_stock, then directly installing the Print component, and finally submitting the completed workstation.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Provides a general pattern for installing components with potential dependencies, emphasizing sequential verification of prerequisites.
- **dependency-cu08-cu08-r04**: Confirms that font, glyph, layout, raster, runtime, and text components are already present in the starting_stock, which are likely prerequisites for the Print component.
- **component-installation-prerequisite-dependencies**: Suggests verifying dependencies before installation to avoid irreversible failures.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm that all required prerequisites (font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready) are present and that print_ready is not already available.
2. **Install the Print component** using the `install_print` tool if it is not already ready. This step consumes 1 work unit and 1 call.
3. **Submit the installation** using the `submit_installation` tool once print_ready is confirmed in available_outputs. Submission does not consume work units or calls.

## Cautions
- Ensure no unlisted dependencies exist for the Print component. While the starting_stock includes layout_ready and raster_ready, which are often prerequisites for Print, the agent should verify this explicitly.
- Installing the Print component when prerequisites are missing will void the image and end the order. Always confirm the current state via inspection before installation.
- Submit only after print_ready is achieved to avoid unnecessary installations and conserve work units.

Current observations and environment feedback always override this skill.