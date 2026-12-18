# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components with prerequisite validation to deliver a workstation meeting the required outputs.

## Possible Strategies
1. Validate existing components (font_ready, glyph_ready, runtime_ready)
2. Install missing prerequisites for Preview and Print
3. Install Preview and Print components
4. Submit the completed workstation

## Retrieved Lessons
- **Prerequisite Validation**: Use shared validation to ensure dependencies are met before installation (from dependency-cu09-cu09-r06)
- **Dependency Order**: Follow the observed sequence of installing text_ready, screen_ready, preview_ready, and print_ready (from dependency-cu09-cu09-r11)
- **Work Unit Management**: Track remaining work units (initially 11, reduces by 1 per installation)

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, runtime_ready are present
2. **Install text_ready** via install_text (required for preview_ready)
3. **Install screen_ready** via install_screen (required for preview_ready)
4. **Install preview_ready** via install_preview
5. **Install print_ready** via install_print
6. **Submit** the installation with submit_installation when both preview_ready and print_ready are confirmed

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available)
- Starting_stock includes font_ready, glyph_ready, runtime_ready
- Ensure all dependencies are installed before attempting to install preview_ready or print_ready
- Submit only when both preview_ready and print_ready are confirmed in available_outputs