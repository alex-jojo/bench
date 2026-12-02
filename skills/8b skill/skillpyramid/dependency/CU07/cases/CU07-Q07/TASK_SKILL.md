# Install Export and Print Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install required components to achieve both `export_ready` and `print_ready` outputs while managing work units and call limits.

## Possible Strategies
1. Install shared dependencies (runtime, glyph) first as they are prerequisites for both targets
2. Install parallel dependencies (font, text, layout, raster) needed for both Export and Print
3. Install target-specific components (pdf for Export, print for Print)
4. Submit when both required outputs are available

## Retrieved Lessons
- Use shared runtime-glyph sequence for both targets (from dependency-cu07-cu07-r01, r13, r07)
- Install font/text/layout/raster as foundational components for both outputs
- Ensure strict dependency order to avoid image voidance
- Manage work units efficiently with 11 available units

## Execution Checklist
1. **Initial Inspection**: Confirm no components are ready in `available_outputs`  
   - Use `inspect` to verify starting_stock state

2. **Install Runtime**:  
   - Command: `install_runtime`  
   - Produces: `runtime_ready`  
   - Prerequisite: None  

3. **Install Glyph**:  
   - Command: `install_glyph`  
   - Produces: `glyph_ready`  
   - Prerequisite: `runtime_ready`  

4. **Install Font**:  
   - Command: `install_font`  
   - Produces: `font_ready`  
   - Prerequisite: `glyph_ready`  

5. **Install Text**:  
   - Command: `install_text`  
   - Produces: `text_ready`  
   - Prerequisite: `font_ready`  

6. **Install Layout**:  
   - Command: `install_layout`  
   - Produces: `layout_ready`  
   - Prerequisite: `text_ready`  

7. **Install Raster**:  
   - Command: `install_raster`  
   - Produces: `raster_ready`  
   - Prerequisite: `layout_ready`  

8. **Install PDF (for Export)**:  
   - Command: `install_pdf`  
   - Produces: `pdf_ready`  
   - Prerequisite: `raster_ready`  

9. **Install Export**:  
   - Command: `install_export`  
   - Produces: `export_ready`  
   - Prerequisite: `pdf_ready`  

10. **Install Print**:  
    - Command: `install_print`  
    - Produces: `print_ready`  
    - Prerequisite: `raster_ready`  

11. **Submit Installation**:  
    - Command: `submit_installation`  
    - Valid only when both `export_ready` and `print_ready` are in `available_outputs`

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available) - optimize installation order
- Must complete all required outputs before submission
- Do not reorder steps that violate dependency chains (e.g., install export before pdf)
- Monitor remaining calls (13 available) to avoid exceeding limits