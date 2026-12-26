# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components on a workstation, ensuring all prerequisites are met before submission.

## Possible Strategies
Install required components in sequence, prioritizing prerequisites for each target output. Verify dependencies for Export, Preview, and Print before installation.

## Retrieved Lessons
- **Export Prerequisites**: Requires `text_ready`, `raster_ready`, and `pdf_ready` (from dependency-cu10-cu10-r01). 
- **Preview Prerequisites**: Requires `layout_ready` and `screen_ready` (from dependency-cu10-cu10-r11). 
- **Print Prerequisites**: Requires `text_ready` and `raster_ready` (from dependency-cu10-cu10-r13). 
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image (from dependency-cu10-cu10-r06). 

## Execution Checklist
1. **Verify Starting Stock**: Confirm `font_ready`, `glyph_ready`, `runtime_ready` are present (starting_stock). 
2. **Install Prerequisites**:
   - If `text_ready` is missing, install `text_ready` (tool: `install_text`). 
   - If `raster_ready` is missing, install `raster_ready` (tool: `install_raster`). 
   - If `pdf_ready` is missing, install `pdf_ready` (tool: `install_pdf`). 
   - If `layout_ready` is missing, install `layout_ready` (tool: `install_layout`). 
   - If `screen_ready` is missing, install `screen_ready` (tool: `install_screen`). 
3. **Install Target Components**:
   - Install `export_ready` (tool: `install_export`). 
   - Install `preview_ready` (tool: `install_preview`). 
   - Install `print_ready` (tool: `install_print`). 
4. **Confirm Availability**: Ensure `export_ready`, `preview_ready`, and `print_ready` are in `available_outputs`. 
5. **Submit Installation**: Use `submit_installation` when all required outputs are ready. 

## Cautions
- Installing components already present will void the image (dependency-cu10-cu10-r06). 
- Ensure sufficient work units (11 available). 
- Verify prerequisites for each component before installation to avoid voiding the image. 
- Work units are consumed per installation attempt; optimize order to stay within limits. 

Current observations and environment feedback always override this skill.