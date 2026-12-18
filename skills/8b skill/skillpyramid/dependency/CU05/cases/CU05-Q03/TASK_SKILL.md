# Print Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component and achieve print_ready output with minimal calls.

## Possible Strategies
Install required components in dependency order: font, text, raster, then print.

## Retrieved Lessons
- Use core-component-installation to install foundational components.
- Install raster before print to satisfy prerequisites.

## Execution Checklist
1. **Inspect Initial State**: Confirm glyph_ready and runtime_ready are available.
2. **Install Font**: Use install_font to produce font_ready.
3. **Install Text**: Use install_text to produce text_ready.
4. **Install Raster**: Use install_raster to produce raster_ready.
5. **Install Print**: Use install_print to produce print_ready.
6. **Submit Installation**: Use submit_installation to finalize and end the work order.

## Cautions
- Ensure all prerequisites are met before installing print.
- Verify available_outputs after each installation step.
- Avoid installing with insufficient work units.

Current observations and environment feedback always override this skill.