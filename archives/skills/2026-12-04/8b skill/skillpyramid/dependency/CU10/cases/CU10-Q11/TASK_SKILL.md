# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve `preview_ready` and `print_ready` outputs, then submit the completed workstation.

## Possible Strategies
1. Verify that `preview_ready` and `print_ready` are not already present in `available_outputs`.
2. Install `preview_ready` using `install_preview` after confirming prerequisites (runtime, glyph, font, layout, screen) are met.
3. Install `print_ready` using `install_print` after confirming prerequisites (runtime, glyph, font, text, raster) are met.
4. Submit the installation once both outputs are confirmed.

## Retrieved Lessons
- **Print Prerequisites**: `install_print` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` (all present in starting stock).  
- **Preview Prerequisites**: `install_preview` requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `screen_ready` (all present in starting stock).  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image. This task avoids this by leveraging pre-installed dependencies.  
- **Resource Management**: Each installation consumes 1 work unit (11 available, leaving 9 after installation).  

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to confirm `preview_ready` and `print_ready` are not in `available_outputs`.  
   - Verify starting stock includes all prerequisites (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `screen_ready`, `text_ready`, `raster_ready`).  

2. **Install Preview**:  
   - Execute `install_preview` to produce `preview_ready`.  

3. **Install Print**:  
   - Execute `install_print` to produce `print_ready`.  

4. **Submit Installation**:  
   - Use `submit_installation` only when both `preview_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- **Prerequisite Validation**: Ensure all dependencies are met before installation to avoid voiding the image.  
- **Work Unit Limits**: 11 work units are available; installing two components will leave 9 units.  
- **Submission Dependency**: Submission fails if either `preview_ready` or `print_ready` is missing.  
- **No Redundant Steps**: Avoid reinstalling components already in `starting_stock`.  

Current observations and environment feedback always override this skill.