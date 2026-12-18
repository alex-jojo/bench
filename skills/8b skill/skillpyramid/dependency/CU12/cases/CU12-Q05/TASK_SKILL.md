# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target output of `preview_ready AND print_ready` when font, glyph, and runtime components are already available.

## Possible Strategies
Install Preview first (as it is a prerequisite for Print) using the `install_preview` tool, then install Print using the `install_print` tool. Verify prerequisites are met before installation to avoid voiding the image.

## Retrieved Lessons
- **Print Requires Preview**: Print installation depends on Preview being ready (from dependency-cu12-cu12-r14).
- **Glyph Foundation**: Preview requires Glyph foundation, which is already available from starting stock (from dependency-cu12-cu12-r11).
- **Work Unit Management**: Limited work units (11 available) require efficient installation sequencing.

## Execution Checklist
1. **Inspect Available Outputs**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are in `available_outputs` using `inspect`.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
3. **Install Print**: Execute `install_print` to produce `print_ready` (requires `preview_ready`).  
4. **Submit Installation**: Use `submit_installation` when both `preview_ready` and `print_ready` are in `available_outputs`.  

## Cautions
- **Prerequisite Checks**: Installing Print without Preview voids the image. Always verify `preview_ready` before installing Print.  
- **Work Unit Limits**: Each installation consumes 1 work unit. Ensure sufficient units (11 available) for all steps.  
- **No Redundant Installs**: Avoid reinstalling components already in `available_outputs` to prevent image voiding.  
- **Order Dependency**: Preview must be installed before Print due to explicit dependency rules.  

Current observations and environment feedback always override this skill.